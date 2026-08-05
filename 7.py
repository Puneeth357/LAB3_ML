import pandas as pd
import numpy as np

df = pd.read_excel(
    r"C:\Users\punee\Downloads\Lab Session Data (2).xlsx",
    sheet_name="marketing_campaign"
)

cols = [
    "Income",
    "Recency",
    "MntWines",
    "MntFruits",
    "MntMeatProducts"
]

A = df.loc[0, cols].tolist()
B = df.loc[1, cols].tolist()

def dot_product(a, b):
    s = 0
    for i in range(len(a)):
        s = s + a[i] * b[i]
    return s

def euclidean_norm(a):
    s = 0
    for i in range(len(a)):
        s = s + a[i] ** 2
    return s ** 0.5

my_dot = dot_product(A, B)
my_norm_A = euclidean_norm(A)
my_norm_B = euclidean_norm(B)

np_dot = np.dot(A, B)
np_norm_A = np.linalg.norm(A)
np_norm_B = np.linalg.norm(B)

print("My Dot Product:", my_dot)
print("NumPy Dot Product:", np_dot)

print("My Norm A:", my_norm_A)
print("NumPy Norm A:", np_norm_A)

print("My Norm B:", my_norm_B)
print("NumPy Norm B:", np_norm_B)