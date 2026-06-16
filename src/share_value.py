import yfinance as yf

ticker = yf.Ticker("INFY")

shares_outstanding = ticker.info["sharesOutstanding"]

enterprise_value = 52278280778.60

fair_value_per_share = (
    enterprise_value / shares_outstanding
)

print(f"Shares Outstanding: {shares_outstanding:,.0f}")
print(f"Fair Value Per Share: ${fair_value_per_share:.2f}")
current_price = ticker.info["currentPrice"]

print(f"Current Price: ${current_price:.2f}")

upside = (
    fair_value_per_share/current_price - 1
) * 100

print(f"Upside: {upside:.2f}%")