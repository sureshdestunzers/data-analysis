import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import numpy as np

def load_and_prepare_data():
    """Load the gold price data and prepare it for analysis"""
    # Read the CSV file
    df = pd.read_csv('gold.csv')
    
    # Convert Date column to datetime
    df['Date'] = pd.to_datetime(df['Date'], format='%m/%d/%Y')
    
    # Sort by date (oldest first)
    df = df.sort_values('Date')
    
    # Remove rows with N/A values in Volume
    df = df[df['Volume'] != 'N/A']
    
    # Convert numeric columns to float
    numeric_columns = ['Close/Last', 'Volume', 'Open', 'High', 'Low']
    for col in numeric_columns:
        df[col] = pd.to_numeric(df[col], errors='coerce')
    
    # Calculate additional metrics
    df['Daily_Range'] = df['High'] - df['Low']
    df['Price_Change'] = df['Close/Last'] - df['Open']
    df['Price_Change_Pct'] = (df['Price_Change'] / df['Open']) * 100
    
    # Add moving averages
    df['MA_7'] = df['Close/Last'].rolling(window=7).mean()
    df['MA_30'] = df['Close/Last'].rolling(window=30).mean()
    df['MA_90'] = df['Close/Last'].rolling(window=90).mean()
    
    return df

def create_price_trend_plot(df):
    """Create a comprehensive price trend plot"""
    plt.figure(figsize=(15, 10))
    
    # Main price chart with moving averages
    plt.subplot(2, 2, 1)
    plt.plot(df['Date'], df['Close/Last'], label='Close Price', color='gold', linewidth=1)
    plt.plot(df['Date'], df['MA_7'], label='7-day MA', color='blue', alpha=0.7)
    plt.plot(df['Date'], df['MA_30'], label='30-day MA', color='red', alpha=0.7)
    plt.plot(df['Date'], df['MA_90'], label='90-day MA', color='green', alpha=0.7)
    plt.title('Gold Price Trend with Moving Averages (₹)')
    plt.xlabel('Date')
    plt.ylabel('Price (₹)')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.xticks(rotation=45)
    
    # Volume chart
    plt.subplot(2, 2, 2)
    plt.bar(df['Date'], df['Volume'], color='lightblue', alpha=0.7, width=1)
    plt.title('Trading Volume Over Time')
    plt.xlabel('Date')
    plt.ylabel('Volume')
    plt.xticks(rotation=45)
    plt.grid(True, alpha=0.3)
    
    # Daily price range
    plt.subplot(2, 2, 3)
    plt.plot(df['Date'], df['Daily_Range'], color='orange', linewidth=1)
    plt.title('Daily Price Range (High - Low)')
    plt.xlabel('Date')
    plt.ylabel('Price Range (₹)')
    plt.xticks(rotation=45)
    plt.grid(True, alpha=0.3)
    
    # Price change percentage
    plt.subplot(2, 2, 4)
    colors = ['red' if x < 0 else 'green' for x in df['Price_Change_Pct']]
    plt.bar(df['Date'], df['Price_Change_Pct'], color=colors, alpha=0.6, width=1)
    plt.title('Daily Price Change (%)')
    plt.xlabel('Date')
    plt.ylabel('Change (%)')
    plt.xticks(rotation=45)
    plt.grid(True, alpha=0.3)
    plt.axhline(y=0, color='black', linestyle='-', linewidth=0.5)
    
    plt.tight_layout()
    plt.show()

def create_distribution_plots(df):
    """Create distribution analysis plots"""
    plt.figure(figsize=(15, 8))
    
    # Price distribution
    plt.subplot(2, 3, 1)
    plt.hist(df['Close/Last'], bins=50, color='gold', alpha=0.7, edgecolor='black')
    plt.title('Distribution of Gold Prices (₹)')
    plt.xlabel('Price (₹)')
    plt.ylabel('Frequency')
    plt.grid(True, alpha=0.3)
    
    # Volume distribution
    plt.subplot(2, 3, 2)
    plt.hist(df['Volume'], bins=50, color='lightblue', alpha=0.7, edgecolor='black')
    plt.title('Distribution of Trading Volume')
    plt.xlabel('Volume')
    plt.ylabel('Frequency')
    plt.grid(True, alpha=0.3)
    
    # Price change distribution
    plt.subplot(2, 3, 3)
    plt.hist(df['Price_Change_Pct'], bins=50, color='lightgreen', alpha=0.7, edgecolor='black')
    plt.title('Distribution of Daily Price Changes (%)')
    plt.xlabel('Price Change (%)')
    plt.ylabel('Frequency')
    plt.grid(True, alpha=0.3)
    plt.axvline(x=0, color='red', linestyle='--', alpha=0.7)
    
    # Box plot of prices by year
    plt.subplot(2, 3, 4)
    df['Year'] = df['Date'].dt.year
    years_to_show = sorted(df['Year'].unique())[-5:]  # Last 5 years
    recent_data = df[df['Year'].isin(years_to_show)]
    
    box_data = [recent_data[recent_data['Year'] == year]['Close/Last'].values for year in years_to_show]
    plt.boxplot(box_data, labels=years_to_show)
    plt.title('Price Distribution by Year (Recent 5 Years)')
    plt.xlabel('Year')
    plt.ylabel('Price (₹)')
    plt.grid(True, alpha=0.3)
    
    # Scatter plot: Volume vs Price
    plt.subplot(2, 3, 5)
    plt.scatter(df['Volume'], df['Close/Last'], alpha=0.5, color='purple', s=1)
    plt.title('Volume vs Price Relationship')
    plt.xlabel('Volume')
    plt.ylabel('Price (₹)')
    plt.grid(True, alpha=0.3)
    
    # Price range analysis
    plt.subplot(2, 3, 6)
    plt.scatter(df['Close/Last'], df['Daily_Range'], alpha=0.5, color='red', s=1)
    plt.title('Price vs Daily Range')
    plt.xlabel('Price (₹)')
    plt.ylabel('Daily Range (₹)')
    plt.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.show()

def create_monthly_analysis(df):
    """Create monthly and seasonal analysis"""
    plt.figure(figsize=(15, 10))
    
    # Add month and year columns
    df['Month'] = df['Date'].dt.month
    df['Year'] = df['Date'].dt.year
    df['Month_Name'] = df['Date'].dt.strftime('%B')
    
    # Monthly average prices
    monthly_avg = df.groupby('Month_Name')['Close/Last'].mean().reindex([
        'January', 'February', 'March', 'April', 'May', 'June',
        'July', 'August', 'September', 'October', 'November', 'December'
    ])
    
    plt.subplot(2, 2, 1)
    monthly_avg.plot(kind='bar', color='gold', alpha=0.7)
    plt.title('Average Gold Price by Month (₹)')
    plt.xlabel('Month')
    plt.ylabel('Average Price (₹)')
    plt.xticks(rotation=45)
    plt.grid(True, alpha=0.3)
    
    # Yearly trend
    yearly_avg = df.groupby('Year')['Close/Last'].mean()
    plt.subplot(2, 2, 2)
    yearly_avg.plot(kind='line', marker='o', color='blue', linewidth=2)
    plt.title('Average Gold Price by Year (₹)')
    plt.xlabel('Year')
    plt.ylabel('Average Price (₹)')
    plt.grid(True, alpha=0.3)
    plt.xticks(rotation=45)
    
    # Monthly volatility (standard deviation)
    monthly_vol = df.groupby('Month_Name')['Price_Change_Pct'].std().reindex([
        'January', 'February', 'March', 'April', 'May', 'June',
        'July', 'August', 'September', 'October', 'November', 'December'
    ])
    
    plt.subplot(2, 2, 3)
    monthly_vol.plot(kind='bar', color='red', alpha=0.7)
    plt.title('Price Volatility by Month (Std Dev of % Changes)')
    plt.xlabel('Month')
    plt.ylabel('Volatility (%)')
    plt.xticks(rotation=45)
    plt.grid(True, alpha=0.3)
    
    # Heat map of prices by year and month
    plt.subplot(2, 2, 4)
    pivot_data = df.pivot_table(values='Close/Last', index='Year', columns='Month', aggfunc='mean')
    sns.heatmap(pivot_data, annot=False, cmap='YlOrRd', cbar_kws={'label': 'Average Price (₹)'})
    plt.title('Average Gold Price Heatmap (Year vs Month) - ₹')
    plt.xlabel('Month')
    plt.ylabel('Year')
    
    plt.tight_layout()
    plt.show()

def create_technical_analysis(df):
    """Create technical analysis charts"""
    plt.figure(figsize=(15, 8))
    
    # Bollinger Bands
    plt.subplot(2, 1, 1)
    window = 20
    df['BB_Middle'] = df['Close/Last'].rolling(window=window).mean()
    df['BB_Std'] = df['Close/Last'].rolling(window=window).std()
    df['BB_Upper'] = df['BB_Middle'] + (df['BB_Std'] * 2)
    df['BB_Lower'] = df['BB_Middle'] - (df['BB_Std'] * 2)
    
    plt.plot(df['Date'], df['Close/Last'], label='Close Price', color='blue', linewidth=1)
    plt.plot(df['Date'], df['BB_Upper'], label='Upper Bollinger Band', color='red', alpha=0.7)
    plt.plot(df['Date'], df['BB_Lower'], label='Lower Bollinger Band', color='red', alpha=0.7)
    plt.plot(df['Date'], df['BB_Middle'], label='Middle Band (20-day MA)', color='green', alpha=0.7)
    plt.fill_between(df['Date'], df['BB_Upper'], df['BB_Lower'], alpha=0.1, color='gray')
    plt.title('Gold Price with Bollinger Bands (₹)')
    plt.xlabel('Date')
    plt.ylabel('Price (₹)')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.xticks(rotation=45)
    
    # RSI (Relative Strength Index)
    plt.subplot(2, 1, 2)
    delta = df['Close/Last'].diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
    rs = gain / loss
    rsi = 100 - (100 / (1 + rs))
    
    plt.plot(df['Date'], rsi, color='purple', linewidth=1)
    plt.axhline(y=70, color='red', linestyle='--', alpha=0.7, label='Overbought (70)')
    plt.axhline(y=30, color='green', linestyle='--', alpha=0.7, label='Oversold (30)')
    plt.axhline(y=50, color='blue', linestyle='-', alpha=0.5, label='Neutral (50)')
    plt.title('Relative Strength Index (RSI)')
    plt.xlabel('Date')
    plt.ylabel('RSI')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.xticks(rotation=45)
    plt.ylim(0, 100)
    
    plt.tight_layout()
    plt.show()

def print_statistics(df):
    """Print key statistics about the gold price data"""
    print("=" * 60)
    print("INDIAN GOLD PRICE ANALYSIS - KEY STATISTICS (₹)")
    print("=" * 60)
    
    print(f"\nData Range: {df['Date'].min().strftime('%B %d, %Y')} to {df['Date'].max().strftime('%B %d, %Y')}")
    print(f"Total Trading Days: {len(df)}")
    
    print(f"\nPrice Statistics:")
    print(f"  Highest Price: ₹{df['High'].max():,.2f}")
    print(f"  Lowest Price: ₹{df['Low'].min():,.2f}")
    print(f"  Average Close Price: ₹{df['Close/Last'].mean():,.2f}")
    print(f"  Current Price (Latest): ₹{df['Close/Last'].iloc[-1]:,.2f}")
    
    print(f"\nVolume Statistics:")
    print(f"  Highest Volume: {df['Volume'].max():,.0f}")
    print(f"  Average Volume: {df['Volume'].mean():,.0f}")
    
    print(f"\nPrice Movement:")
    positive_days = len(df[df['Price_Change'] > 0])
    negative_days = len(df[df['Price_Change'] < 0])
    print(f"  Days with Positive Change: {positive_days} ({positive_days/len(df)*100:.1f}%)")
    print(f"  Days with Negative Change: {negative_days} ({negative_days/len(df)*100:.1f}%)")
    print(f"  Largest Single Day Gain: {df['Price_Change_Pct'].max():.2f}%")
    print(f"  Largest Single Day Loss: {df['Price_Change_Pct'].min():.2f}%")
    
    print(f"\nVolatility:")
    print(f"  Average Daily Range: ₹{df['Daily_Range'].mean():,.2f}")
    print(f"  Price Volatility (Std Dev): {df['Price_Change_Pct'].std():.2f}%")

def main():
    """Main function to run the complete gold price analysis"""
    print("Loading and analyzing Indian gold price data (₹)...")
    
    try:
        # Load and prepare data
        df = load_and_prepare_data()
        
        # Print statistics
        print_statistics(df)
        
        # Create visualizations
        print("\nGenerating visualizations...")
        print("1. Creating price trend plots...")
        create_price_trend_plot(df)
        
        print("2. Creating distribution analysis...")
        create_distribution_plots(df)
        
        print("3. Creating monthly/seasonal analysis...")
        create_monthly_analysis(df)
        
        print("4. Creating technical analysis...")
        create_technical_analysis(df)
        
        print("\nAnalysis complete! All charts have been displayed.")
        
    except FileNotFoundError:
        print("Error: Could not find 'gold.cvs.csv' file in the current directory.")
        print("Please make sure the file exists and try again.")
    except Exception as e:
        print(f"An error occurred: {str(e)}")

if __name__ == "__main__":
    main()