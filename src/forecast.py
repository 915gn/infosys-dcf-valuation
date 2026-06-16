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

df = df.sort_index()

df["Revenue Growth"] = df["Revenue"].pct_change()

print("\nHistorical Data:\n")
print(df)

avg_growth = df["Revenue Growth"].mean()
avg_ebit_margin = (df["EBIT"] / df["Revenue"]).mean()
avg_fcf_margin = (df["FCF"] / df["Revenue"]).mean()

last_revenue = df["Revenue"].iloc[-1]

forecast_years = []

for year in range(1, 6):

    revenue_forecast = last_revenue * ((1 + avg_growth) ** year)

    ebit_forecast = revenue_forecast * avg_ebit_margin

    fcf_forecast = revenue_forecast * avg_fcf_margin

    forecast_years.append([
        2026 + year,
        revenue_forecast,
        ebit_forecast,
        fcf_forecast
    ])

forecast_df = pd.DataFrame(
    forecast_years,
    columns=[
        "Year",
        "Revenue",
        "EBIT",
        "FCF"
    ]
)

print("\nForecast:\n")
print(forecast_df)