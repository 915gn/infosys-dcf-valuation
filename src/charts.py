import matplotlib.pyplot as plt

years = [2027, 2028, 2029, 2030, 2031]

fcf = [
    3605782029,
    3730109136,
    3858723033,
    3991771528,
    4129407526
]

plt.figure(figsize=(8,5))
plt.plot(years, fcf, marker="o")

plt.title("Projected Free Cash Flow")
plt.xlabel("Year")
plt.ylabel("FCF ($)")

plt.grid(True)

plt.show()