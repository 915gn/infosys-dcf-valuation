import pandas as pd

# Your DCF assumptions
forecast_fcfs = [
    3605782029,
    3730109136,
    3858723033,
    3991771528,
    4129407526
]

shares_outstanding = 4048604994

wacc_values = [0.08, 0.09, 0.10]
growth_values = [0.02, 0.03, 0.04]

results = []

for wacc in wacc_values:

    row = []

    for growth in growth_values:

        pv_fcfs = sum(
            fcf / ((1 + wacc) ** year)
            for year, fcf in enumerate(forecast_fcfs, start=1)
        )

        terminal_value = (
            forecast_fcfs[-1] * (1 + growth)
        ) / (wacc - growth)

        pv_terminal = terminal_value / ((1 + wacc) ** 5)

        enterprise_value = pv_fcfs + pv_terminal

        fair_value = (
            enterprise_value / shares_outstanding
        )

        row.append(round(fair_value, 2))

    results.append(row)

sensitivity = pd.DataFrame(
    results,
    index=["8%", "9%", "10%"],
    columns=["2%", "3%", "4%"]
)

print("\nFair Value Per Share Sensitivity\n")
print(sensitivity)

sensitivity.to_csv(
    "data/sensitivity_analysis.csv"
)

print(
    "\nSaved to data/sensitivity_analysis.csv"
)