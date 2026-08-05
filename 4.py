import pandas as pd

df = pd.read_excel(
    r"C:\Users\punee\Downloads\Lab Session Data (2).xlsx",
    sheet_name="marketing_campaign"
)

def minkowski_distance(a, b, p):
    s = 0

    for i in range(len(a)):
        s = s + abs(a[i] - b[i]) ** p

    d = s ** (1 / p)

    return d

cols = [
    "Income",
    "Recency",
    "MntWines",
    "MntFruits",
    "MntMeatProducts"
]

v1 = df.loc[0, cols].tolist()
v2 = df.loc[1, cols].tolist()

print("Manhattan Distance =", minkowski_distance(v1, v2, 1))
print("Euclidean Distance =", minkowski_distance(v1, v2, 2))