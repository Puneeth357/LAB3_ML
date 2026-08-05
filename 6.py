import pandas as pd
from scipy.spatial.distance import minkowski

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

p = 3

my_distance = minkowski_distance(v1, v2, p)
scipy_distance = minkowski(v1, v2, p)

print("My Function :", my_distance)
print("Scipy Function :", scipy_distance)
print("Difference :", abs(my_distance - scipy_distance))