import pandas as pd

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

def statistics(data):
    mean_list = []
    variance_list = []
    std_list = []

    for col in data.columns:
        values = data[col].tolist()
        mean_list.append(mean_value(values))
        variance_list.append(variance_value(values))
        std_list.append(std_value(values))

    return mean_list, variance_list, std_list

mean_list, variance_list, std_list = statistics(data)

result = pd.DataFrame({
    "Feature": data.columns,
    "Mean": mean_list,
    "Variance": variance_list,
    "Standard Deviation": std_list
})

print(result)