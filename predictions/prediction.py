import pandas as pd
import yfinance as yf
from prophet import Prophet
import matplotlib.pyplot as plt 

print("downloading reliace data")
df = yf.download('RELIANCE.NS',start='2025-01-01', end='2026-03-24')

df.columns = df.columns.get_level_values(0)

df = df[['Close']].reset_index()

df = df.rename(columns={'Date': 'ds', 'Close': 'y'})
df['ds'] = pd.to_datetime(df['ds']).dt.tz_localize(None)  
print("Data ready for Prophet!")
print(df.tail())

model = Prophet(
    daily_seasonality=False,
    weekly_seasonality=True,
    yearly_seasonality=True,
    changepoint_prior_scale=0.05   
)
model.fit(df)
print(" Model trained!")

future = model.make_future_dataframe(periods=90)
forecast = model.predict(future)


fig1 = model.plot(forecast)
plt.title('Reliance Stock — 90 Day Forecast')
plt.xlabel('Date')
plt.ylabel('Price (INR)')
plt.tight_layout()
plt.savefig('forecast.png')
plt.show()


fig2 = model.plot_components(forecast)
plt.tight_layout()
plt.savefig('components.png')
plt.show()


last_actual = df['y'].iloc[-1]
predicted_90 = forecast['yhat'].iloc[-1]
predicted_upper = forecast['yhat_upper'].iloc[-1]
predicted_lower = forecast['yhat_lower'].iloc[-1]

print("\n" + "="*45)
print("RELIANCE--SUMMARY")
print("="*45)
print(f"Last known price   : ₹{float(last_actual):.2f}")
print(f"Predicted (90 days): ₹{float(predicted_90):.2f}")
print(f"Best case          : ₹{float(predicted_upper):.2f}")
print(f"Worst case         : ₹{float(predicted_lower):.2f}")
change = ((float(predicted_90) - float(last_actual)) / float(last_actual)) * 100
print(f"Expected change    : {change:.2f}%")
print("="*45)