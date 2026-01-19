"""
Generate Sample Data
Creates synthetic price data for testing the DMA strategy.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta


def generate_trending_data(
    start_price: float = 100.0,
    n_days: int = 1000,
    trend: float = 0.0005,
    volatility: float = 0.02,
    start_date: str = '2020-01-01'
) -> pd.DataFrame:
    """
    Generate synthetic price data with a trend component.

    Parameters:
    -----------
    start_price : float
        Initial price (default: 100.0)
    n_days : int
        Number of days to generate (default: 1000)
    trend : float
        Daily trend/drift (default: 0.0005 or 0.05%)
    volatility : float
        Daily volatility (default: 0.02 or 2%)
    start_date : str
        Start date (default: '2020-01-01')

    Returns:
    --------
    pd.DataFrame
        DataFrame with 'date' and 'close' columns
    """
    # Generate dates
    start = pd.to_datetime(start_date)
    dates = [start + timedelta(days=i) for i in range(n_days)]

    # Generate prices using geometric Brownian motion
    prices = [start_price]

    for _ in range(n_days - 1):
        # Random daily return with trend
        daily_return = np.random.normal(trend, volatility)
        new_price = prices[-1] * (1 + daily_return)
        prices.append(new_price)

    # Create DataFrame
    df = pd.DataFrame({
        'date': dates,
        'close': prices
    })

    return df


def generate_oscillating_data(
    start_price: float = 100.0,
    n_days: int = 1000,
    cycle_length: int = 200,
    amplitude: float = 20.0,
    noise: float = 5.0,
    start_date: str = '2020-01-01'
) -> pd.DataFrame:
    """
    Generate synthetic price data with oscillating pattern.

    Parameters:
    -----------
    start_price : float
        Base price (default: 100.0)
    n_days : int
        Number of days to generate (default: 1000)
    cycle_length : int
        Length of one complete cycle in days (default: 200)
    amplitude : float
        Amplitude of oscillation (default: 20.0)
    noise : float
        Random noise level (default: 5.0)
    start_date : str
        Start date (default: '2020-01-01')

    Returns:
    --------
    pd.DataFrame
        DataFrame with 'date' and 'close' columns
    """
    # Generate dates
    start = pd.to_datetime(start_date)
    dates = [start + timedelta(days=i) for i in range(n_days)]

    # Generate oscillating prices
    t = np.arange(n_days)
    prices = start_price + amplitude * np.sin(2 * np.pi * t / cycle_length)

    # Add random noise
    prices += np.random.normal(0, noise, n_days)

    # Create DataFrame
    df = pd.DataFrame({
        'date': dates,
        'close': prices
    })

    return df


if __name__ == '__main__':
    # Generate trending data
    trending_data = generate_trending_data(
        start_price=100.0,
        n_days=1000,
        trend=0.0003,
        volatility=0.015
    )

    # Save to CSV
    trending_data.to_csv('sample_data_trending.csv', index=False)
    print("Generated sample_data_trending.csv")
    print(f"Date range: {trending_data['date'].min()} to {trending_data['date'].max()}")
    print(f"Price range: ${trending_data['close'].min():.2f} to ${trending_data['close'].max():.2f}")

    # Generate oscillating data
    oscillating_data = generate_oscillating_data(
        start_price=100.0,
        n_days=1000,
        cycle_length=250,
        amplitude=25.0,
        noise=3.0
    )

    # Save to CSV
    oscillating_data.to_csv('sample_data_oscillating.csv', index=False)
    print("\nGenerated sample_data_oscillating.csv")
    print(f"Date range: {oscillating_data['date'].min()} to {oscillating_data['date'].max()}")
    print(f"Price range: ${oscillating_data['close'].min():.2f} to ${oscillating_data['close'].max():.2f}")
