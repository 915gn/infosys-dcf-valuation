import yfinance as yf

ticker = yf.Ticker("INFY")

print("\nCompany:")
print(ticker.info["longName"])

print("\nIncome Statement:")
print(ticker.financials.head())

print("\nCash Flow:")
print(ticker.cashflow.head())