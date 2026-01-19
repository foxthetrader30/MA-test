"""
Example: Run DMA Backtest
Demonstrates how to use the Double Moving Average backtesting system.
"""

import sys
import os

# Add parent directory to path to import src modules
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pandas as pd
from src.data_handler import DataHandler
from src.strategy import DMAStrategy
from src.backtest import Backtest


def run_example_backtest():
    """Run a complete example backtest."""

    print("=" * 70)
    print("DOUBLE MOVING AVERAGE (DMA) BACKTEST EXAMPLE")
    print("=" * 70)

    # Step 1: Create or load sample data
    print("\n[Step 1] Loading sample data...")

    # You can either:
    # A) Load from CSV file:
    #    data_handler = DataHandler('path/to/your/data.csv')

    # B) Create sample data directly:
    from generate_sample_data import generate_trending_data

    # Generate synthetic data
    sample_data = generate_trending_data(
        start_price=100.0,
        n_days=500,
        trend=0.0004,
        volatility=0.015,
        start_date='2022-01-01'
    )

    print(f"   Generated {len(sample_data)} days of synthetic price data")
    print(f"   Date range: {sample_data['date'].min()} to {sample_data['date'].max()}")
    print(f"   Price range: ${sample_data['close'].min():.2f} to ${sample_data['close'].max():.2f}")

    # Initialize data handler
    data_handler = DataHandler(sample_data)
    data = data_handler.get_data()

    # Step 2: Create strategy
    print("\n[Step 2] Creating DMA strategy...")

    # Create DMA strategy with custom parameters
    strategy = DMAStrategy(
        fast_period=20,   # 20-day moving average
        slow_period=50    # 50-day moving average
    )

    print(f"   {strategy}")

    # Step 3: Initialize backtest
    print("\n[Step 3] Initializing backtest engine...")

    backtest = Backtest(
        strategy=strategy,
        data=data,
        initial_capital=10000.0,  # $10,000 starting capital
        commission=0.1            # 0.1% commission per trade
    )

    # Step 4: Run backtest
    print("\n[Step 4] Running backtest...")
    print("-" * 70)

    portfolio = backtest.run()

    # Step 5: Display results
    print("\n[Step 5] Backtest Results")
    print("-" * 70)

    backtest.print_summary()

    # Step 6: Access detailed data
    print("\n[Step 6] Additional Analysis")
    print("-" * 70)

    # Get all trades
    trades = backtest.get_trades()

    if len(trades) > 0:
        print("\nAll trades executed:")
        print(trades[['action', 'price', 'shares', 'value']].to_string())

        # Calculate some additional statistics
        buy_trades = trades[trades['action'] == 'BUY']
        sell_trades = trades[trades['action'] == 'SELL']

        print(f"\nTotal BUY trades: {len(buy_trades)}")
        print(f"Total SELL trades: {len(sell_trades)}")

        if len(buy_trades) > 0:
            print(f"Average BUY price: ${buy_trades['price'].mean():.2f}")
        if len(sell_trades) > 0:
            print(f"Average SELL price: ${sell_trades['price'].mean():.2f}")
    else:
        print("\nNo trades were executed (insufficient data or no crossovers detected)")

    # Get portfolio data
    portfolio_data = backtest.get_portfolio()
    print(f"\nFinal portfolio value: ${portfolio_data['total'].iloc[-1]:,.2f}")
    print(f"Initial capital: ${backtest.initial_capital:,.2f}")
    print(f"Absolute gain/loss: ${portfolio_data['total'].iloc[-1] - backtest.initial_capital:,.2f}")

    print("\n" + "=" * 70)
    print("BACKTEST COMPLETE")
    print("=" * 70)


def run_comparison_backtest():
    """Compare different MA period combinations."""

    print("\n" + "=" * 70)
    print("COMPARING DIFFERENT MA PERIOD COMBINATIONS")
    print("=" * 70)

    from generate_sample_data import generate_trending_data

    # Generate data
    sample_data = generate_trending_data(
        start_price=100.0,
        n_days=500,
        trend=0.0004,
        volatility=0.015
    )

    data_handler = DataHandler(sample_data)
    data = data_handler.get_data()

    # Test different parameter combinations
    parameter_sets = [
        (10, 30),   # Fast: 10, Slow: 30
        (20, 50),   # Fast: 20, Slow: 50
        (50, 200),  # Fast: 50, Slow: 200 (classic)
    ]

    results = []

    for fast, slow in parameter_sets:
        print(f"\nTesting Fast: {fast}, Slow: {slow}")
        print("-" * 70)

        strategy = DMAStrategy(fast_period=fast, slow_period=slow)
        backtest = Backtest(
            strategy=strategy,
            data=data,
            initial_capital=10000.0,
            commission=0.1
        )

        backtest.run()
        metrics = backtest.get_metrics().get_metrics()

        results.append({
            'fast': fast,
            'slow': slow,
            'total_return': metrics['total_return'],
            'sharpe_ratio': metrics['sharpe_ratio'],
            'max_drawdown_pct': metrics['max_drawdown_pct'],
            'num_trades': len(backtest.get_trades())
        })

    # Display comparison
    print("\n" + "=" * 70)
    print("COMPARISON RESULTS")
    print("=" * 70)

    results_df = pd.DataFrame(results)
    print(results_df.to_string(index=False))

    print("\n" + "=" * 70)


if __name__ == '__main__':
    # Run basic example
    run_example_backtest()

    # Uncomment to run comparison
    # run_comparison_backtest()
