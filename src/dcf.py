def discount_cashflows(fcfs, wacc):
    return sum(
        fcf / ((1 + wacc) ** year)
        for year, fcf in enumerate(fcfs, start=1)
    )

def terminal_value(last_fcf, wacc, growth):
    return (
        last_fcf * (1 + growth)
    ) / (wacc - growth)

forecast_fcfs = [1200, 1320, 1452, 1597, 1757]

wacc = 0.10
terminal_growth = 0.03

pv_fcfs = discount_cashflows(forecast_fcfs, wacc)

tv = terminal_value(
    forecast_fcfs[-1],
    wacc,
    terminal_growth
)

pv_tv = tv / ((1 + wacc) ** 5)

enterprise_value = pv_fcfs + pv_tv

print(f"Enterprise Value: {enterprise_value:,.2f}")