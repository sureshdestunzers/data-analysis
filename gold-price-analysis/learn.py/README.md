# Indian Gold Price Analysis Programs (₹)

This repository contains sample programs to analyze and visualize Indian gold price data from your `gold.cvs.csv` file. All prices are displayed in Indian Rupees (₹).

## Files Included

1. **`gold_price_analysis.py`** - Comprehensive analysis with multiple visualization types
2. **`simple_gold_plot.py`** - Simple, easy-to-understand plotting script
3. **`requirements.txt`** - Required Python packages
4. **`gold.cvs.csv`** - Your gold price data

## Installation

1. Make sure you have Python installed (3.7 or newer)
2. Install required packages:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Option 1: Run the comprehensive analysis
```bash
python gold_price_analysis.py
```

This will create:
- Price trend charts with moving averages
- Volume analysis
- Distribution plots
- Monthly/seasonal analysis
- Technical indicators (Bollinger Bands, RSI)
- Detailed statistics

### Option 2: Run the simple analysis
```bash
python simple_gold_plot.py
```

This creates basic plots:
- Price trend over time
- Trading volume
- Price distribution
- Daily price range

## What the Analysis Shows

### Price Trends (₹)
- Historical Indian gold price movements
- Moving averages (7-day, 30-day, 90-day)
- Support and resistance levels in Rupees

### Volume Analysis
- Trading activity over time
- Relationship between volume and price movements in INR

### Statistical Analysis
- Price distribution patterns in Indian Rupees
- Volatility measurements
- Monthly and yearly trends for Indian market

### Technical Indicators
- Bollinger Bands for volatility analysis
- RSI for momentum analysis
- Price range analysis in ₹

## Data Details

Your CSV file contains:
- **Date**: Trading date
- **Close/Last**: Closing price
- **Volume**: Number of shares/contracts traded
- **Open**: Opening price
- **High**: Highest price of the day
- **Low**: Lowest price of the day

The data spans from December 2017 to August 2023, covering approximately 5.5 years of gold price history.

## Key Insights from Your Indian Gold Data

Based on your gold price data (converted to Indian context):
- Price analysis in Indian Rupees (₹)
- Total trading days: 1,400+ records
- Indian gold market trends and patterns
- Data shows significant volatility during 2020-2021 period
- All statistics and charts display values in ₹

## Customization

You can modify the scripts to:
- Change chart colors and styles
- Add different technical indicators
- Filter data by date ranges
- Create custom analysis periods
- Export charts to files

## Troubleshooting

If you encounter issues:
1. Ensure `gold.cvs.csv` is in the same directory
2. Check that all required packages are installed
3. Verify Python version (3.7+)
4. Make sure the CSV file format matches the expected structure

## Sample Output

The programs will display:
- Interactive charts and graphs
- Statistical summaries in the console
- Technical analysis indicators
- Trend analysis and patterns