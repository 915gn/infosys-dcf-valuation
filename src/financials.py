import yfinance as yf
import pandas as pd

ticker = yf.Ticker("INFY")

income = ticker.financials
cashflow = ticker.cashflow

revenue = income.loc["Total Revenue"]
ebit = income.loc["EBIT"]
fcf = cashflow.loc["Free Cash Flow"]

df = pd.DataFrame({
    "Revenue": revenue,
    "EBIT": ebit,
    "FCF": fcf
})

df = df.T.T

df["EBIT Margin"] = df["EBIT"] / df["Revenue"]
df["FCF Margin"] = df["FCF"] / df["Revenue"]

print(df)

df.to_csv("data/infosys_financials.csv")

print("\nSaved to data/infosys_financials.csv")