import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_excel(
    r"C:\Users\punee\Downloads\Lab Session Data (2).xlsx",
    sheet_name="marketing_campaign"
)

feature = df["Income"].dropna()

mean = np.mean(feature)
variance = np.var(feature)

hist, bins = np.histogram(feature, bins=10)

print("Mean =", mean)
print("Variance =", variance)

print("\nHistogram Values")
print(hist)

print("\nBin Edges")
print(bins)

plt.hist(feature, bins=10)
plt.title("Histogram of Income")
plt.xlabel("Income")
plt.ylabel("Frequency")
plt.grid(True)
plt.show()