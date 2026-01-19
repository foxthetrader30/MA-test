"""
Data Handler Module
Handles loading and preprocessing of historical price data for backtesting.
"""

import pandas as pd
import numpy as np
from typing import Union


class DataHandler:
    """
    Handles loading and preprocessing of historical price data.
    """

    def __init__(self, data: Union[pd.DataFrame, str]):
        """
        Initialize DataHandler with price data.

        Parameters:
        -----------
        data : pd.DataFrame or str
            Either a DataFrame with price data or path to CSV file
            Expected columns: 'date' (or datetime index) and 'close' (required)
        """
        if isinstance(data, str):
            self.df = self._load_from_csv(data)
        elif isinstance(data, pd.DataFrame):
            self.df = data.copy()
        else:
            raise ValueError("Data must be either a DataFrame or path to CSV file")

        self._validate_data()
        self._prepare_data()

    def _load_from_csv(self, filepath: str) -> pd.DataFrame:
        """Load data from CSV file."""
        try:
            df = pd.read_csv(filepath)
            return df
        except Exception as e:
            raise ValueError(f"Error loading CSV file: {e}")

    def _validate_data(self):
        """Validate that required columns exist."""
        if self.df.empty:
            raise ValueError("Data is empty")

        # Check for close price column (case insensitive)
        close_cols = [col for col in self.df.columns if col.lower() == 'close']
        if not close_cols:
            raise ValueError("Data must contain 'close' price column")

        # Standardize column name
        if close_cols[0] != 'close':
            self.df.rename(columns={close_cols[0]: 'close'}, inplace=True)

    def _prepare_data(self):
        """Prepare data for backtesting."""
        # Handle date column if it exists
        date_cols = [col for col in self.df.columns if col.lower() in ['date', 'datetime', 'time']]

        if date_cols:
            date_col = date_cols[0]
            if date_col in self.df.columns:
                self.df[date_col] = pd.to_datetime(self.df[date_col])
                self.df.set_index(date_col, inplace=True)

        # Ensure index is sorted
        if isinstance(self.df.index, pd.DatetimeIndex):
            self.df.sort_index(inplace=True)

        # Remove any NaN values in close prices
        self.df = self.df[self.df['close'].notna()]

    def get_data(self) -> pd.DataFrame:
        """Return the prepared DataFrame."""
        return self.df

    def get_close_prices(self) -> pd.Series:
        """Return close prices as a Series."""
        return self.df['close']
