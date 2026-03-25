import pandas as pd
import numpy as np 
import yfinance as yf
import matplotlib.pyplot as plt 
import seaborn as sns 

stocks = ['RELIANCE.NS','TCS.NS','INFY.NS', 'HDFCBANK.NS', 'WIPRO.NS', 'ITC.NS']
data = yf.download(stocks, start='2025-01-01', end='2026-03-24')['Close']
data.to_csv("data.csv")

print("missing values:\n",data.isnull().sum())
data = data.ffill()
print("Data is cleaned now!")

returns = ((data.iloc[-1] - data.iloc[0]) / data.iloc[0]) * 100
returns = returns.sort_values(ascending=False)
print(f"Yearly Returns (%):{returns}%")

plt.figure(figsize=(10, 5))
returns.plot(kind='bar', color='blue')
plt.title('Stock Returns (%)')
plt.ylabel('Return %')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('returns.png')   
plt.show()

#volatility
daily_returns = data.pct_change()
volatility = daily_returns.std() * np.sqrt(252)

plt.figure(figsize=(10, 5))
volatility.sort_values().plot(kind='barh', color='tomato')
plt.title('Stock Volatility (Annualized Risk)')
plt.tight_layout()
plt.savefig('volatility.png')
plt.show()

#Correlation 
corr = daily_returns.corr()

plt.figure(figsize=(8, 6))
sns.heatmap(corr, annot=True, cmap='coolwarm', fmt='.2f')
plt.title('Stock Correlation Heatmap')
plt.tight_layout()
plt.savefig('correlation.png')
plt.show()

#Moving average
stock = data['RELIANCE.NS']
ma30 = stock.rolling(window=30).mean()
ma7  = stock.rolling(window=7).mean()

plt.figure(figsize=(12, 5))
plt.plot(stock, label='Reliance Price', alpha=0.6)
plt.plot(ma30, label='30-Day MA', linewidth=2)
plt.plot(ma7,  label='7-Day MA',  linewidth=2, linestyle='--')
plt.title('Reliance — Price vs Moving Averages')
plt.legend()
plt.tight_layout()
plt.savefig('moving_avg.png')
plt.show()
