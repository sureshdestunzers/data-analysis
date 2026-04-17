import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from statsmodels.tsa.seasonal import seasonal_decompose
from statsmodels.tsa.seasonal import seasonal_decompose
# Load dataset (replace with your actual path)
NO = pd.read_csv('city_day.csv.csv')

# Drop rows with missing NO or NO2 values
NO.dropna(inplace=True, subset=['NO', 'NO2'])

# Convert Date column to datetime
NO['Date'] = pd.to_datetime(NO['Date'], dayfirst=True)

# Inspect dataset
print(NO.info())
print(NO.describe())

# Check for missing values
print(NO.isna().sum())

# Line plots for NOx, NO, NO2
sns.lineplot(data=NO, x='Date', y='NOx', color='green')
sns.lineplot(data=NO, x='Date', y='NO', color='red')
sns.lineplot(data=NO, x='Date', y='NO2', color='blue')
plt.title('AIR QUALITY IN AHMEDABAD')
plt.xlabel('Date')
plt.ylabel('Air Quality Index')
#plt.show()

# Moving averages
NO['MA30_NO'] = NO['NO'].rolling(window=30).mean()
NO['MA30_NO2'] = NO['NO2'].rolling(window=30).mean()

# Plot NO with moving average
plt.figure(figsize=(10, 5))
plt.plot(NO['Date'], NO['NO'], color='gold', alpha=0.5, label='NO quality')
plt.plot(NO['Date'], NO['MA30_NO'], color='red', label='30-day MA')
plt.title('AIR QUALITY IN AHMEDABAD with 30-day Moving Average (NO)')
plt.xlabel('Date')
plt.ylabel('Air Quality Index')
plt.legend()
#plt.show()

# Plot NO2 with moving average
plt.figure(figsize=(10, 5))
plt.plot(NO['Date'], NO['NO2'], color='gold', alpha=0.5, label='NO2 quality')
plt.plot(NO['Date'], NO['MA30_NO2'], color='red', label='30-day MA')
plt.title('AIR QUALITY IN AHMEDABAD with 30-day Moving Average (NO2)')
plt.xlabel('Date')
plt.ylabel('Air Quality Index')
plt.legend()
#plt.show()

if 'AQI' in NO.columns:
    decomp = seasonal_decompose(NO['AQI'].dropna(), model='additive', period=10)
    decomp.plot()
    plt.show()
else:
    decomp = seasonal_decompose(NO['NO'].dropna(), model='additive', period=10)
    decomp.plot()
    plt.show()
    
# Fit ARIMA model (auto ARIMA can be done with pmdarima package)
model = ARIMA(gold_silver['Silver'], order=(5,1,0))  # example order, tune as needed
model_fit = model.fit()

# Forecast next 90 days
forecast = model_fit.get_forecast(steps=90)
forecast_index = pd.date_range(start=gold_silver.index[-1] + pd.Timedelta(days=1), periods=90)

# Plot forecast
plt.figure(figsize=(10, 5))
plt.plot(AQI.index, AQI['NO'], label='Observed', color='gold')
plt.plot(forecast_index, forecast.predicted_mean, label='Forecast', color='blue')
plt.fill_between(forecast_index,
forecast.conf_int().iloc[:, 0],
forecast.conf_int().iloc[:, 1], color='blue', alpha=0.2)
plt.title('NO AQIForecast')
plt.xlabel('Date')
plt.ylabel('AIR QUALITY INDEX')
plt.legend()
plt.show()