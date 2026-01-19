"""
Double Moving Average (DMA) Strategy
Implements a crossover strategy using fast and slow moving averages.
"""

import pandas as pd
import numpy as np


class DMAStrategy:
    """
    Double Moving Average Crossover Strategy.

    Generates buy signals when fast MA crosses above slow MA (bullish crossover).
    Generates sell signals when fast MA crosses below slow MA (bearish crossover).
    """

    def __init__(self, fast_period: int = 50, slow_period: int = 200):
        """
        Initialize DMA Strategy.

        Parameters:
        -----------
        fast_period : int
            Period for fast moving average (default: 50)
        slow_period : int
            Period for slow moving average (default: 200)
        """
        if fast_period >= slow_period:
            raise ValueError("Fast period must be less than slow period")

        self.fast_period = fast_period
        self.slow_period = slow_period

    def calculate_signals(self, prices: pd.Series) -> pd.DataFrame:
        """
        Calculate trading signals based on moving average crossovers.

        Parameters:
        -----------
        prices : pd.Series
            Series of close prices

        Returns:
        --------
        pd.DataFrame
            DataFrame with columns: close, fast_ma, slow_ma, signal, position
        """
        df = pd.DataFrame(index=prices.index)
        df['close'] = prices

        # Calculate moving averages
        df['fast_ma'] = prices.rolling(window=self.fast_period, min_periods=self.fast_period).mean()
        df['slow_ma'] = prices.rolling(window=self.slow_period, min_periods=self.slow_period).mean()

        # Generate signals
        # Signal: 1 when fast MA > slow MA, 0 otherwise
        df['signal'] = 0.0
        df.loc[df['fast_ma'] > df['slow_ma'], 'signal'] = 1.0

        # Generate trading positions (buy/sell orders)
        # Position changes from 0 to 1 (buy) or 1 to 0 (sell)
        df['position'] = df['signal'].diff()

        # Clean up NaN values
        df['position'].fillna(0, inplace=True)

        return df

    def get_trade_signals(self, signals_df: pd.DataFrame) -> pd.DataFrame:
        """
        Extract specific buy and sell signals from position changes.

        Parameters:
        -----------
        signals_df : pd.DataFrame
            DataFrame returned from calculate_signals()

        Returns:
        --------
        pd.DataFrame
            DataFrame with only rows where trades occur
            Columns: close, fast_ma, slow_ma, action
        """
        # Buy signals: position = 1 (crossover up)
        buys = signals_df[signals_df['position'] == 1.0].copy()
        buys['action'] = 'BUY'

        # Sell signals: position = -1 (crossover down)
        sells = signals_df[signals_df['position'] == -1.0].copy()
        sells['action'] = 'SELL'

        # Combine and sort
        trades = pd.concat([buys, sells])
        trades = trades.sort_index()

        return trades[['close', 'fast_ma', 'slow_ma', 'action']]

    def __str__(self):
        return f"DMA Strategy (Fast: {self.fast_period}, Slow: {self.slow_period})"
