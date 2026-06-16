import yfinance as yf
import pandas as pd

# --------------------
# Load Data
# --------------------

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

avg_growth = df["Revenue Growth"].mean()
avg_ebit_margin = (df["EBIT"] / df["Revenue"]).mean()
avg_fcf_margin = (df["FCF"] / df["Revenue"]).mean()

# --------------------
# Forecast
# --------------------

last_revenue = df["Revenue"].iloc[-1]

forecast_fcfs = []

for year in range(1, 6):

    revenue_forecast = last_revenue * ((1 + avg_growth) ** year)

    fcf_forecast = revenue_forecast * avg_fcf_margin

    forecast_fcfs.append(fcf_forecast)

# --------------------
# DCF
# --------------------

WACC = 0.10
TERMINAL_GROWTH = 0.03

pv_fcfs = sum(
    fcf / ((1 + WACC) ** year)
    for year, fcf in enumerate(forecast_fcfs, start=1)
)

terminal_value = (
    forecast_fcfs[-1] * (1 + TERMINAL_GROWTH)
) / (WACC - TERMINAL_GROWTH)

pv_terminal = terminal_value / ((1 + WACC) ** 5)

enterprise_value = pv_fcfs + pv_terminal

print("\nForecast FCFs:")
for fcf in forecast_fcfs:
    print(f"{fcf:,.0f}")

print("\nEnterprise Value:")
print(f"${enterprise_value:,.2f}")