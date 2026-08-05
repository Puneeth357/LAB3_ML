import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel(
    r"C:\Users\punee\Downloads\Lab Session Data (2).xlsx",
    sheet_name="marketing_campaign"
)

def minkowski_distance(a, b, p):
    s = 0

    for i in range(len(a)):
        s = s + abs(a[i] - b[i]) ** p

    return s ** (1 / p)

cols = [
    "Income",
    "Recency",
    "MntWines",
    "MntFruits",
    "MntMeatProducts"
]

v1 = df.loc[0, cols].tolist()
v2 = df.loc[1, cols].tolist()

p_values = []
distances = []

for p in range(1, 11):
    p_values.append(p)
    distances.append(minkowski_distance(v1, v2, p))

print("P Values:", p_values)
print("Distances:", distances)

plt.plot(p_values, distances, marker="o")
plt.xlabel("p")
plt.ylabel("Minkowski Distance")
plt.title("Minkowski Distance for p = 1 to 10")
plt.grid(True)
plt.show()