import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

def simple_gold_analysis():
    """Simple Indian gold price analysis with basic plots"""
    
    # Read the CSV file
    print("Loading Indian gold price data (₹)...")
    df = pd.read_csv('gold.cvs.csv')
    
    # Convert Date to datetime and sort
    df['Date'] = pd.to_datetime(df['Date'], format='%m/%d/%Y')
    df = df.sort_values('Date')
    
    # Remove N/A values and convert to numeric
    df = df[df['Volume'] != 'N/A']
    df['Close/Last'] = pd.to_numeric(df['Close/Last'])
    df['Volume'] = pd.to_numeric(df['Volume'])
    df['High'] = pd.to_numeric(df['High'])
    df['Low'] = pd.to_numeric(df['Low'])
    df['Open'] = pd.to_numeric(df['Open'])
    
    # Create a figure with multiple subplots
    fig, axes = plt.subplots(2, 2, figsize=(15, 10))
    fig.suptitle('Indian Gold Price Analysis Dashboard (₹)', fontsize=16, fontweight='bold')
    
    # Plot 1: Price trend over time
    axes[0, 0].plot(df['Date'], df['Close/Last'], color='gold', linewidth=1.5)
    axes[0, 0].set_title('Gold Price Over Time (₹)')
    axes[0, 0].set_xlabel('Date')
    axes[0, 0].set_ylabel('Price (₹)')
    axes[0, 0].grid(True, alpha=0.3)
    axes[0, 0].tick_params(axis='x', rotation=45)
    
    # Plot 2: Trading volume
    axes[0, 1].bar(df['Date'], df['Volume'], color='lightblue', alpha=0.7, width=2)
    axes[0, 1].set_title('Trading Volume')
    axes[0, 1].set_xlabel('Date')
    axes[0, 1].set_ylabel('Volume')
    axes[0, 1].grid(True, alpha=0.3)
    axes[0, 1].tick_params(axis='x', rotation=45)
    
    # Plot 3: Price distribution
    axes[1, 0].hist(df['Close/Last'], bins=30, color='gold', alpha=0.7, edgecolor='black')
    axes[1, 0].set_title('Distribution of Gold Prices (₹)')
    axes[1, 0].set_xlabel('Price (₹)')
    axes[1, 0].set_ylabel('Frequency')
    axes[1, 0].grid(True, alpha=0.3)
    
    # Plot 4: High-Low range
    daily_range = df['High'] - df['Low']
    axes[1, 1].plot(df['Date'], daily_range, color='red', linewidth=1)
    axes[1, 1].set_title('Daily Price Range (High - Low)')
    axes[1, 1].set_xlabel('Date')
    axes[1, 1].set_ylabel('Price Range (₹)')
    axes[1, 1].grid(True, alpha=0.3)
    axes[1, 1].tick_params(axis='x', rotation=45)
    
    plt.tight_layout()
    plt.show()
    
    # Print some basic statistics
    print("\n" + "="*50)
    print("BASIC INDIAN GOLD PRICE STATISTICS (₹)")
    print("="*50)
    print(f"Data period: {df['Date'].min().strftime('%m/%d/%Y')} to {df['Date'].max().strftime('%m/%d/%Y')}")
    print(f"Total records: {len(df)}")
    print(f"Highest price: ₹{df['High'].max():,.2f}")
    print(f"Lowest price: ₹{df['Low'].min():,.2f}")
    print(f"Average closing price: ₹{df['Close/Last'].mean():,.2f}")
    print(f"Latest closing price: ₹{df['Close/Last'].iloc[-1]:,.2f}")
    print(f"Average daily volume: {df['Volume'].mean():,.0f}")
    print(f"Average daily range: ₹{daily_range.mean():,.2f}")

if __name__ == "__main__":
    simple_gold_analysis()