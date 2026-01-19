"""
Performance Metrics Module
Calculates key performance metrics for backtesting results.
"""

import pandas as pd
import numpy as np


class PerformanceMetrics:
    """
    Calculates and stores performance metrics for a trading strategy.
    """

    def __init__(self, equity_curve: pd.Series, trades: pd.DataFrame = None, risk_free_rate: float = 0.0):
        """
        Initialize PerformanceMetrics.

        Parameters:
        -----------
        equity_curve : pd.Series
            Series of portfolio values over time
        trades : pd.DataFrame, optional
            DataFrame containing trade information
        risk_free_rate : float
            Annual risk-free rate for Sharpe ratio calculation (default: 0.0)
        """
        self.equity_curve = equity_curve
        self.trades = trades
        self.risk_free_rate = risk_free_rate
        self.metrics = {}
        self._calculate_metrics()

    def _calculate_metrics(self):
        """Calculate all performance metrics."""
        self.metrics['total_return'] = self._calculate_total_return()
        self.metrics['annualized_return'] = self._calculate_annualized_return()
        self.metrics['sharpe_ratio'] = self._calculate_sharpe_ratio()
        self.metrics['max_drawdown'] = self._calculate_max_drawdown()
        self.metrics['max_drawdown_pct'] = self._calculate_max_drawdown_pct()
        self.metrics['volatility'] = self._calculate_volatility()
        self.metrics['win_rate'] = self._calculate_win_rate()
        self.metrics['profit_factor'] = self._calculate_profit_factor()

    def _calculate_total_return(self) -> float:
        """Calculate total return (%)."""
        if len(self.equity_curve) < 2:
            return 0.0
        initial_value = self.equity_curve.iloc[0]
        final_value = self.equity_curve.iloc[-1]
        return ((final_value - initial_value) / initial_value) * 100

    def _calculate_annualized_return(self) -> float:
        """Calculate annualized return (%)."""
        if len(self.equity_curve) < 2:
            return 0.0

        total_return = self.metrics.get('total_return', self._calculate_total_return())

        # Estimate number of years
        if isinstance(self.equity_curve.index, pd.DatetimeIndex):
            days = (self.equity_curve.index[-1] - self.equity_curve.index[0]).days
            years = days / 365.25
        else:
            # Assume daily data if no datetime index
            years = len(self.equity_curve) / 252  # 252 trading days

        if years == 0:
            return 0.0

        # Annualized return formula: (1 + total_return)^(1/years) - 1
        annualized = (((1 + total_return / 100) ** (1 / years)) - 1) * 100
        return annualized

    def _calculate_sharpe_ratio(self) -> float:
        """Calculate Sharpe ratio."""
        if len(self.equity_curve) < 2:
            return 0.0

        # Calculate daily returns
        returns = self.equity_curve.pct_change().dropna()

        if len(returns) == 0 or returns.std() == 0:
            return 0.0

        # Annualize: assuming daily data
        # Daily risk-free rate
        daily_rf = self.risk_free_rate / 252

        # Sharpe ratio = (mean return - risk free rate) / std deviation
        excess_returns = returns - daily_rf
        sharpe = excess_returns.mean() / returns.std()

        # Annualize
        sharpe_annualized = sharpe * np.sqrt(252)

        return sharpe_annualized

    def _calculate_max_drawdown(self) -> float:
        """Calculate maximum drawdown in absolute terms."""
        if len(self.equity_curve) < 2:
            return 0.0

        # Calculate running maximum
        running_max = self.equity_curve.expanding().max()

        # Calculate drawdown
        drawdown = self.equity_curve - running_max

        # Maximum drawdown (most negative value)
        max_dd = drawdown.min()

        return max_dd

    def _calculate_max_drawdown_pct(self) -> float:
        """Calculate maximum drawdown as percentage."""
        if len(self.equity_curve) < 2:
            return 0.0

        # Calculate running maximum
        running_max = self.equity_curve.expanding().max()

        # Calculate drawdown percentage
        drawdown_pct = ((self.equity_curve - running_max) / running_max) * 100

        # Maximum drawdown percentage (most negative value)
        max_dd_pct = drawdown_pct.min()

        return max_dd_pct

    def _calculate_volatility(self) -> float:
        """Calculate annualized volatility (%)."""
        if len(self.equity_curve) < 2:
            return 0.0

        # Calculate daily returns
        returns = self.equity_curve.pct_change().dropna()

        if len(returns) == 0:
            return 0.0

        # Annualize volatility (assuming daily data)
        volatility = returns.std() * np.sqrt(252) * 100

        return volatility

    def _calculate_win_rate(self) -> float:
        """Calculate win rate (%) from trades."""
        if self.trades is None or len(self.trades) == 0:
            return 0.0

        # This is a simplified version - would need trade-by-trade P&L
        # For now, return N/A
        return np.nan

    def _calculate_profit_factor(self) -> float:
        """Calculate profit factor (gross profit / gross loss)."""
        if self.trades is None or len(self.trades) == 0:
            return 0.0

        # This is a simplified version - would need trade-by-trade P&L
        # For now, return N/A
        return np.nan

    def get_metrics(self) -> dict:
        """Return all calculated metrics."""
        return self.metrics

    def print_summary(self):
        """Print a formatted summary of performance metrics."""
        print("\n" + "=" * 60)
        print("PERFORMANCE METRICS SUMMARY")
        print("=" * 60)
        print(f"Total Return:              {self.metrics['total_return']:>12.2f}%")
        print(f"Annualized Return:         {self.metrics['annualized_return']:>12.2f}%")
        print(f"Sharpe Ratio:              {self.metrics['sharpe_ratio']:>12.2f}")
        print(f"Maximum Drawdown:          {self.metrics['max_drawdown']:>12.2f}")
        print(f"Maximum Drawdown (%):      {self.metrics['max_drawdown_pct']:>12.2f}%")
        print(f"Volatility (Annualized):   {self.metrics['volatility']:>12.2f}%")
        print("=" * 60 + "\n")
