import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

def convert_usd_to_inr_gold_data(usd_csv_file='gold.cvs.csv', conversion_rate=83.0):
    """
    Convert USD gold price data to INR and create analysis
    
    Parameters:
    - usd_csv_file: Path to the CSV file with USD gold prices
    - conversion_rate: USD to INR conversion rate (default: 83.0)
    """
    
    print(f"Converting USD gold prices to INR using rate: 1 USD = ₹{conversion_rate}")
    
    # Read the original USD data
    df = pd.read_csv(usd_csv_file)
    
    # Convert Date to datetime and sort
    df['Date'] = pd.to_datetime(df['Date'], format='%m/%d/%Y')
    df = df.sort_values('Date')
    
    # Remove N/A values and convert to numeric
    df = df[df['Volume'] != 'N/A']
    numeric_columns = ['Close/Last', 'Volume', 'Open', 'High', 'Low']
    for col in numeric_columns:
        if col != 'Volume':  # Don't convert volume
            df[col] = pd.to_numeric(df[col]) * conversion_rate
        else:
            df[col] = pd.to_numeric(df[col])
    
    # Calculate additional metrics
    df['Daily_Range'] = df['High'] - df['Low']
    df['Price_Change'] = df['Close/Last'] - df['Open']
    df['Price_Change_Pct'] = (df['Price_Change'] / df['Open']) * 100
    
    return df

def create_indian_gold_dashboard(df):
    """Create a comprehensive Indian gold price dashboard"""
    
    # Create dashboard
    fig = plt.figure(figsize=(16, 12))
    fig.suptitle('Indian Gold Market Analysis Dashboard (₹)', fontsize=18, fontweight='bold')
    
    # 1. Price trend with Indian context
    plt.subplot(3, 2, 1)
    plt.plot(df['Date'], df['Close/Last'], color='gold', linewidth=2)
    plt.title('Gold Price Trend in Indian Market (₹)', fontsize=14)
    plt.xlabel('Date')
    plt.ylabel('Price per unit (₹)')
    plt.grid(True, alpha=0.3)
    plt.xticks(rotation=45)
    
    # Add annotations for significant events (Indian context)
    max_price_idx = df['Close/Last'].idxmax()
    min_price_idx = df['Close/Last'].idxmin()
    
    plt.annotate(f'Peak: ₹{df.loc[max_price_idx, "Close/Last"]:,.0f}',
                xy=(df.loc[max_price_idx, 'Date'], df.loc[max_price_idx, 'Close/Last']),
                xytext=(10, 10), textcoords='offset points',
                bbox=dict(boxstyle='round,pad=0.3', facecolor='yellow', alpha=0.7),
                arrowprops=dict(arrowstyle='->', connectionstyle='arc3,rad=0'))
    
    plt.annotate(f'Low: ₹{df.loc[min_price_idx, "Close/Last"]:,.0f}',
                xy=(df.loc[min_price_idx, 'Date'], df.loc[min_price_idx, 'Close/Last']),
                xytext=(10, -20), textcoords='offset points',
                bbox=dict(boxstyle='round,pad=0.3', facecolor='lightblue', alpha=0.7),
                arrowprops=dict(arrowstyle='->', connectionstyle='arc3,rad=0'))
    
    # 2. Volume analysis
    plt.subplot(3, 2, 2)
    plt.bar(df['Date'], df['Volume'], color='lightcoral', alpha=0.6, width=2)
    plt.title('Trading Volume in Indian Market', fontsize=14)
    plt.xlabel('Date')
    plt.ylabel('Volume')
    plt.grid(True, alpha=0.3)
    plt.xticks(rotation=45)
    
    # 3. Monthly average prices (Indian festivals context)
    plt.subplot(3, 2, 3)
    df['Month'] = df['Date'].dt.month
    df['Month_Name'] = df['Date'].dt.strftime('%B')
    
    monthly_avg = df.groupby('Month_Name')['Close/Last'].mean().reindex([
        'January', 'February', 'March', 'April', 'May', 'June',
        'July', 'August', 'September', 'October', 'November', 'December'
    ])
    
    colors = ['lightblue' if month in ['October', 'November'] else 'gold' 
              for month in monthly_avg.index]  # Highlight festival season
    
    monthly_avg.plot(kind='bar', color=colors, alpha=0.8)
    plt.title('Average Gold Price by Month (₹)\n*Festival Season Highlighted*', fontsize=14)
    plt.xlabel('Month')
    plt.ylabel('Average Price (₹)')
    plt.xticks(rotation=45)
    plt.grid(True, alpha=0.3)
    
    # 4. Price distribution
    plt.subplot(3, 2, 4)
    plt.hist(df['Close/Last'], bins=40, color='gold', alpha=0.7, edgecolor='black')
    plt.title('Distribution of Gold Prices (₹)', fontsize=14)
    plt.xlabel('Price (₹)')
    plt.ylabel('Frequency')
    plt.axvline(df['Close/Last'].mean(), color='red', linestyle='--', 
                label=f'Average: ₹{df["Close/Last"].mean():,.0f}')
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    # 5. Yearly trend
    plt.subplot(3, 2, 5)
    df['Year'] = df['Date'].dt.year
    yearly_avg = df.groupby('Year')['Close/Last'].mean()
    
    yearly_avg.plot(kind='line', marker='o', color='darkgreen', linewidth=3, markersize=8)
    plt.title('Yearly Average Gold Price Trend (₹)', fontsize=14)
    plt.xlabel('Year')
    plt.ylabel('Average Price (₹)')
    plt.grid(True, alpha=0.3)
    
    # 6. Daily returns distribution
    plt.subplot(3, 2, 6)
    colors = ['red' if x < 0 else 'green' for x in df['Price_Change_Pct']]
    plt.hist(df['Price_Change_Pct'], bins=50, color='lightgreen', alpha=0.7, edgecolor='black')
    plt.title('Daily Returns Distribution (%)', fontsize=14)
    plt.xlabel('Daily Return (%)')
    plt.ylabel('Frequency')
    plt.axvline(x=0, color='red', linestyle='--', alpha=0.7)
    plt.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.show()

def print_indian_gold_statistics(df):
    """Print comprehensive statistics for Indian gold market"""
    
    print("\n" + "="*70)
    print("🇮🇳 COMPREHENSIVE INDIAN GOLD MARKET ANALYSIS 🇮🇳")
    print("="*70)
    
    # Basic statistics
    print(f"\n📊 BASIC STATISTICS:")
    print(f"   Data Period: {df['Date'].min().strftime('%d %B %Y')} to {df['Date'].max().strftime('%d %B %Y')}")
    print(f"   Total Trading Days: {len(df):,}")
    print(f"   Highest Price: ₹{df['High'].max():,.2f}")
    print(f"   Lowest Price: ₹{df['Low'].min():,.2f}")
    print(f"   Current Price: ₹{df['Close/Last'].iloc[-1]:,.2f}")
    print(f"   Average Price: ₹{df['Close/Last'].mean():,.2f}")
    print(f"   Price Range: ₹{df['High'].max() - df['Low'].min():,.2f}")
    
    # Price movement analysis
    positive_days = len(df[df['Price_Change'] > 0])
    negative_days = len(df[df['Price_Change'] < 0])
    
    print(f"\n📈 PRICE MOVEMENT ANALYSIS:")
    print(f"   Bullish Days: {positive_days:,} ({positive_days/len(df)*100:.1f}%)")
    print(f"   Bearish Days: {negative_days:,} ({negative_days/len(df)*100:.1f}%)")
    print(f"   Best Single Day: +{df['Price_Change_Pct'].max():.2f}%")
    print(f"   Worst Single Day: {df['Price_Change_Pct'].min():.2f}%")
    print(f"   Average Daily Change: {df['Price_Change_Pct'].mean():.3f}%")
    
    # Volatility analysis
    print(f"\n📊 VOLATILITY ANALYSIS:")
    print(f"   Daily Volatility: {df['Price_Change_Pct'].std():.2f}%")
    print(f"   Average Daily Range: ₹{df['Daily_Range'].mean():,.2f}")
    print(f"   Maximum Daily Range: ₹{df['Daily_Range'].max():,.2f}")
    
    # Festival season analysis (Oct-Nov)
    festival_data = df[df['Date'].dt.month.isin([10, 11])]
    if not festival_data.empty:
        print(f"\n🎆 FESTIVAL SEASON ANALYSIS (Oct-Nov):")
        print(f"   Festival Season Avg Price: ₹{festival_data['Close/Last'].mean():,.2f}")
        print(f"   Festival Premium: {((festival_data['Close/Last'].mean() / df['Close/Last'].mean()) - 1) * 100:+.1f}%")
        print(f"   Festival Season Volume: {festival_data['Volume'].mean():,.0f}")
    
    # Recent performance (last 30 days)
    recent_data = df.tail(30)
    print(f"\n🔍 RECENT PERFORMANCE (Last 30 Days):")
    print(f"   Recent Average: ₹{recent_data['Close/Last'].mean():,.2f}")
    print(f"   Recent High: ₹{recent_data['High'].max():,.2f}")
    print(f"   Recent Low: ₹{recent_data['Low'].min():,.2f}")
    print(f"   Recent Volatility: {recent_data['Price_Change_Pct'].std():.2f}%")

def main():
    """Main function for Indian gold analysis"""
    print("🇮🇳 INDIAN GOLD MARKET ANALYSIS SYSTEM 🇮🇳")
    print("="*50)
    
    try:
        # Option to use different conversion rates
        print("\nSelect conversion option:")
        print("1. Use default rate (1 USD = ₹83)")
        print("2. Enter custom USD to INR rate")
        
        choice = input("Enter your choice (1 or 2): ").strip()
        
        if choice == '2':
            try:
                custom_rate = float(input("Enter USD to INR conversion rate: "))
                conversion_rate = custom_rate
            except ValueError:
                print("Invalid rate entered. Using default rate of ₹83")
                conversion_rate = 83.0
        else:
            conversion_rate = 83.0
        
        # Convert data to INR
        df = convert_usd_to_inr_gold_data(conversion_rate=conversion_rate)
        
        # Create dashboard
        print(f"\nGenerating Indian gold market analysis...")
        create_indian_gold_dashboard(df)
        
        # Print statistics
        print_indian_gold_statistics(df)
        
        # Save converted data option
        save_option = input("\nSave converted INR data to CSV? (y/n): ").strip().lower()
        if save_option == 'y':
            output_file = f"indian_gold_prices_inr_{conversion_rate:.0f}.csv"
            df.to_csv(output_file, index=False)
            print(f"✅ Data saved to: {output_file}")
        
        print("\n🎯 Analysis Complete! Happy Trading! 🎯")
        
    except FileNotFoundError:
        print("❌ Error: Could not find 'gold.cvs.csv' file.")
        print("Please ensure the file exists in the current directory.")
    except Exception as e:
        print(f"❌ An error occurred: {str(e)}")

if __name__ == "__main__":
    main()