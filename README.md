# Stock Analysis & Prediction 
## Overview
This project performs **multi-stock analysis** and **time-series forecasting** using real-world stock data.

It combines:
- Exploratory Data Analysis (EDA)
- Risk & volatility analysis
- Future price prediction using Prophet

## Stocks Analyzed
- Reliance Industries
- TCS
- Infosys
- HDFC Bank
- Wipro
- ITC
## Stocks Predicted
- Reliance Industries

Data fetched using **yfinance (Yahoo Finance API)**.

## Tech Stack
- Python
- pandas, numpy
- yfinance
- matplotlib, seaborn
- Prophet

## Features

### 1. Stock Analysis (`analysis.py`)
- Missing value handling
- Yearly returns calculation
- Volatility (risk) analysis
- Correlation heatmap
- Moving averages (7-day, 30-day)

### 2. Forecasting (`prediction.py`)
- Time-series modeling using Prophet
- Trend + seasonality analysis
- 90-day stock prediction
- Confidence intervals (best/worst case)

## Output Visualizations

| Analysis | Forecast |
|--------|--------|
| Returns | Forecast Graph |
| Volatility | Trend Components |
| Correlation | |
| Moving Average | |

---

## How to Run
```bash
pip install -r requirements.txt
#for analysis
python analysis.py
#for predictions 
python predictions.py