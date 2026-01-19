# Double Moving Average (DMA) Backtest Strategy

A Python-based backtesting system for testing Double Moving Average (DMA) crossover trading strategies on historical price data.

## Overview

The Double Moving Average strategy is a technical analysis approach that uses two moving averages:
- **Fast Moving Average (FMA)**: A short-period moving average (e.g., 50 days)
- **Slow Moving Average (SMA)**: A longer-period moving average (e.g., 200 days)

### Trading Signals

- **Buy Signal**: When the FMA crosses above the SMA (bullish crossover)
- **Sell Signal**: When the FMA crosses below the SMA (bearish crossover)

## Features

- Flexible moving average periods (customize fast and slow periods)
- Comprehensive position management (automatic buy/sell execution)
- Performance metrics calculation:
  - Total Return
  - Annualized Return
  - Sharpe Ratio
  - Maximum Drawdown
  - Volatility
- Support for commission/transaction costs
- Sample data generation for testing
- Easy-to-use API

## Project Structure

```
MA-test/
├── src/
│   ├── __init__.py
│   ├── data_handler.py      # Data loading and preprocessing
│   ├── strategy.py           # DMA strategy implementation
│   ├── backtest.py           # Backtesting engine
│   └── metrics.py            # Performance metrics calculation
├── examples/
│   ├── __init__.py
│   ├── generate_sample_data.py   # Sample data generation
│   └── run_backtest.py           # Example backtest script
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd MA-test
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Quick Start

### Basic Usage

```python
import pandas as pd
from src.data_handler import DataHandler
from src.strategy import DMAStrategy
from src.backtest import Backtest

# 1. Load your data (CSV with 'date' and 'close' columns)
data_handler = DataHandler('path/to/your/data.csv')
data = data_handler.get_data()

# 2. Create strategy
strategy = DMAStrategy(
    fast_period=50,   # 50-day moving average
    slow_period=200   # 200-day moving average
)

# 3. Run backtest
backtest = Backtest(
    strategy=strategy,
    data=data,
    initial_capital=10000.0,  # $10,000 starting capital
    commission=0.1            # 0.1% commission per trade
)

portfolio = backtest.run()

# 4. View results
backtest.print_summary()
```

### Running the Example

Generate sample data and run a backtest:

```bash
cd examples
python run_backtest.py
```

This will:
1. Generate synthetic price data
2. Run a DMA backtest with 20/50 period moving averages
3. Display comprehensive performance metrics
4. Show all executed trades

### Generating Sample Data

Create your own synthetic data for testing:

```bash
cd examples
python generate_sample_data.py
```

This creates two CSV files:
- `sample_data_trending.csv`: Trending price data
- `sample_data_oscillating.csv`: Oscillating price data

## Usage Examples

### Using Your Own Data

Your CSV file should have at least these columns:
- `date`: Date in any recognizable format
- `close`: Closing price

Example:
```csv
date,close
2022-01-01,100.50
2022-01-02,101.25
2022-01-03,100.75
```

```python
from src.data_handler import DataHandler
from src.strategy import DMAStrategy
from src.backtest import Backtest

# Load your data
data_handler = DataHandler('your_data.csv')
data = data_handler.get_data()

# Create and run backtest
strategy = DMAStrategy(fast_period=20, slow_period=50)
backtest = Backtest(strategy, data, initial_capital=10000.0)
backtest.run()
backtest.print_summary()
```

### Customizing Strategy Parameters

```python
# Fast crossover (more trades, potentially noisier)
fast_strategy = DMAStrategy(fast_period=10, slow_period=30)

# Classic crossover
classic_strategy = DMAStrategy(fast_period=50, slow_period=200)

# Slow crossover (fewer trades, smoother signals)
slow_strategy = DMAStrategy(fast_period=100, slow_period=300)
```

### Accessing Detailed Results

```python
# Run backtest
backtest = Backtest(strategy, data)
backtest.run()

# Get all trades
trades = backtest.get_trades()
print(trades)

# Get portfolio performance over time
portfolio = backtest.get_portfolio()
print(portfolio[['close', 'total', 'returns']])

# Get performance metrics
metrics = backtest.get_metrics()
metrics_dict = metrics.get_metrics()
print(f"Sharpe Ratio: {metrics_dict['sharpe_ratio']:.2f}")
print(f"Max Drawdown: {metrics_dict['max_drawdown_pct']:.2f}%")
```

### Comparing Multiple Strategies

```python
parameter_sets = [
    (10, 30),
    (20, 50),
    (50, 200),
]

results = []
for fast, slow in parameter_sets:
    strategy = DMAStrategy(fast_period=fast, slow_period=slow)
    backtest = Backtest(strategy, data, initial_capital=10000.0)
    backtest.run()

    metrics = backtest.get_metrics().get_metrics()
    results.append({
        'fast': fast,
        'slow': slow,
        'return': metrics['total_return'],
        'sharpe': metrics['sharpe_ratio']
    })

# Compare results
import pandas as pd
print(pd.DataFrame(results))
```

## Performance Metrics

The backtest calculates the following metrics:

| Metric | Description |
|--------|-------------|
| **Total Return** | Overall percentage return from start to end |
| **Annualized Return** | Return normalized to annual basis |
| **Sharpe Ratio** | Risk-adjusted return (higher is better) |
| **Maximum Drawdown** | Largest peak-to-trough decline in absolute terms |
| **Maximum Drawdown %** | Largest peak-to-trough decline as percentage |
| **Volatility** | Annualized standard deviation of returns |

## Code Structure

### DataHandler (`src/data_handler.py`)
- Loads data from CSV or DataFrame
- Validates required columns
- Handles date parsing and sorting
- Cleans missing values

### DMAStrategy (`src/strategy.py`)
- Calculates fast and slow moving averages
- Generates buy/sell signals based on crossovers
- Tracks position changes

### Backtest (`src/backtest.py`)
- Executes trades based on strategy signals
- Manages positions (buying/selling)
- Tracks portfolio value over time
- Handles transaction costs
- Coordinates metric calculation

### PerformanceMetrics (`src/metrics.py`)
- Calculates all performance metrics
- Provides formatted output
- Handles edge cases (e.g., insufficient data)

## Requirements

- Python 3.7+
- pandas >= 2.0.0
- numpy >= 1.24.0
- matplotlib >= 3.7.0 (for visualization, optional)

## Strategy Considerations

### Pros
- Simple and intuitive
- Trend-following approach
- Objective entry/exit signals
- Avoids emotional trading

### Cons
- Lagging indicator (signals come after moves start)
- Can generate false signals in ranging markets
- Requires sufficient historical data (at least slow_period days)
- May underperform in highly volatile or sideways markets

### Best Practices
1. **Data Quality**: Use clean, consistent price data
2. **Period Selection**: Test different period combinations for your asset
3. **Commission Costs**: Include realistic transaction costs
4. **Risk Management**: Consider adding stop-loss or position sizing
5. **Market Conditions**: Strategy works best in trending markets
6. **Backtesting Period**: Use sufficient historical data
7. **Walk-Forward Analysis**: Test on out-of-sample data

## Future Enhancements

Potential improvements to consider:
- [ ] Add visualization (equity curve, drawdown chart)
- [ ] Implement additional indicators (RSI, MACD, etc.)
- [ ] Add position sizing options (fixed, percentage-based, Kelly criterion)
- [ ] Include stop-loss and take-profit mechanisms
- [ ] Support for multiple assets/portfolio backtesting
- [ ] Export results to CSV/JSON
- [ ] Add more performance metrics (Sortino ratio, Calmar ratio)
- [ ] Implement walk-forward optimization
- [ ] Add real-time data fetching (yfinance, Alpha Vantage, etc.)

## Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.

## License

This project is provided as-is for educational and research purposes.

## Disclaimer

This backtesting system is for educational and research purposes only. Past performance does not guarantee future results. Always conduct thorough testing and risk assessment before deploying any trading strategy with real capital.

## Contact

For questions or suggestions, please open an issue on the repository.

---

**Happy Backtesting!** 📈
