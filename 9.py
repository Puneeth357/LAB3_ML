import pandas as pd
import numpy as np

df = pd.read_excel(
    r"C:\Users\punee\Downloads\Lab Session Data (2).xlsx",
    sheet_name="marketing_campaign"
)

data = df.select_dtypes(include=["int64", "float64"])

def mean_value(x):
    s = 0
    for i in x:
        s = s + i
    return s / len(x)

def variance_value(x):
    m = mean_value(x)
    s = 0
    for i in x:
        s = s + (i - m) ** 2
    return s / len(x)

def std_value(x):
    return variance_value(x) ** 0.5

print("{:<20}{:>12}{:>12}{:>12}{:>12}{:>12}{:>12}".format(
    "Feature", "My Mean", "NP Mean", "My Var", "NP Var", "My Std", "NP Std"
))

for col in data.columns:
    values = data[col].tolist()

    my_mean = mean_value(values)
    np_mean = np.mean(values)

    my_var = variance_value(values)
    np_var = np.var(values)

    my_std = std_value(values)
    np_std = np.std(values)

    print("{:<20}{:>12.2f}{:>12.2f}{:>12.2f}{:>12.2f}{:>12.2f}{:>12.2f}".format(
        col,
        my_mean,
        np_mean,
        my_var,
        np_var,
        my_std,
        np_std
    ))