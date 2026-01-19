"""
Backtesting Engine
Main backtesting engine for executing trading strategies.
"""

import pandas as pd
import numpy as np
from typing import Optional
from .strategy import DMAStrategy
from .metrics import PerformanceMetrics


class Backtest:
    """
    Backtesting engine for executing and evaluating trading strategies.
    """

    def __init__(
        self,
        strategy: DMAStrategy,
        data: pd.DataFrame,
        initial_capital: float = 10000.0,
        commission: float = 0.0
    ):
        """
        Initialize Backtest engine.

        Parameters:
        -----------
        strategy : DMAStrategy
            The trading strategy to backtest
        data : pd.DataFrame
            Historical price data with 'close' column
        initial_capital : float
            Starting capital (default: 10000.0)
        commission : float
            Commission per trade as percentage (default: 0.0)
        """
        self.strategy = strategy
        self.data = data.copy()
        self.initial_capital = initial_capital
        self.commission = commission / 100.0  # Convert to decimal

        # Results storage
        self.signals = None
        self.trades = None
        self.portfolio = None
        self.metrics = None

    def run(self) -> pd.DataFrame:
        """
        Execute the backtest.

        Returns:
        --------
        pd.DataFrame
            Portfolio performance data
        """
        print(f"\nRunning backtest: {self.strategy}")
        print(f"Initial Capital: ${self.initial_capital:,.2f}")
        print(f"Commission: {self.commission * 100:.2f}%")
        print(f"Data points: {len(self.data)}")

        # Generate trading signals
        self.signals = self.strategy.calculate_signals(self.data['close'])

        # Execute trades and track portfolio
        self._execute_trades()

        # Calculate performance metrics
        self._calculate_performance()

        print("\nBacktest completed successfully!")

        return self.portfolio

    def _execute_trades(self):
        """Execute trades based on signals and manage positions."""
        # Initialize portfolio tracking
        portfolio = pd.DataFrame(index=self.signals.index)
        portfolio['close'] = self.signals['close']
        portfolio['signal'] = self.signals['signal']
        portfolio['position'] = self.signals['position']

        # Track holdings (shares owned)
        portfolio['holdings'] = 0.0

        # Track cash
        portfolio['cash'] = float(self.initial_capital)

        # Track total portfolio value
        portfolio['total'] = float(self.initial_capital)

        # Track returns
        portfolio['returns'] = 0.0

        # Execute trades
        current_holdings = 0.0
        current_cash = float(self.initial_capital)

        trades_list = []

        for i, (idx, row) in enumerate(portfolio.iterrows()):
            if i == 0:
                continue

            position_change = row['position']

            # BUY signal (position = 1.0)
            if position_change == 1.0 and current_holdings == 0:
                # Buy with all available cash
                price = row['close']
                shares_to_buy = current_cash / (price * (1 + self.commission))
                cost = shares_to_buy * price * (1 + self.commission)

                current_holdings = shares_to_buy
                current_cash -= cost

                trades_list.append({
                    'date': idx,
                    'action': 'BUY',
                    'price': price,
                    'shares': shares_to_buy,
                    'value': cost,
                    'cash': current_cash
                })

            # SELL signal (position = -1.0)
            elif position_change == -1.0 and current_holdings > 0:
                # Sell all holdings
                price = row['close']
                proceeds = current_holdings * price * (1 - self.commission)

                current_cash += proceeds

                trades_list.append({
                    'date': idx,
                    'action': 'SELL',
                    'price': price,
                    'shares': current_holdings,
                    'value': proceeds,
                    'cash': current_cash
                })

                current_holdings = 0.0

            # Update portfolio tracking
            portfolio.loc[idx, 'holdings'] = current_holdings
            portfolio.loc[idx, 'cash'] = current_cash
            portfolio.loc[idx, 'total'] = current_cash + (current_holdings * row['close'])

        # Calculate returns
        portfolio['returns'] = portfolio['total'].pct_change()

        self.portfolio = portfolio
        self.trades = pd.DataFrame(trades_list)

        if len(self.trades) > 0:
            self.trades.set_index('date', inplace=True)

        print(f"\nTotal trades executed: {len(self.trades)}")

    def _calculate_performance(self):
        """Calculate performance metrics."""
        equity_curve = self.portfolio['total']

        self.metrics = PerformanceMetrics(
            equity_curve=equity_curve,
            trades=self.trades,
            risk_free_rate=0.0
        )

    def get_trades(self) -> pd.DataFrame:
        """Return DataFrame of all trades executed."""
        return self.trades

    def get_portfolio(self) -> pd.DataFrame:
        """Return portfolio performance DataFrame."""
        return self.portfolio

    def get_metrics(self) -> PerformanceMetrics:
        """Return performance metrics object."""
        return self.metrics

    def print_summary(self):
        """Print a summary of backtest results."""
        if self.metrics is None:
            print("No results available. Run backtest first.")
            return

        print("\n" + "=" * 60)
        print("BACKTEST SUMMARY")
        print("=" * 60)
        print(f"Strategy: {self.strategy}")
        print(f"Initial Capital: ${self.initial_capital:,.2f}")
        print(f"Final Capital: ${self.portfolio['total'].iloc[-1]:,.2f}")
        print(f"Total Trades: {len(self.trades)}")

        # Print performance metrics
        self.metrics.print_summary()

        # Print recent trades
        if len(self.trades) > 0:
            print("\nRecent Trades:")
            print("-" * 60)
            print(self.trades.tail(10).to_string())
            print("-" * 60)
