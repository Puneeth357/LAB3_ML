import pandas as pd

df = pd.read_excel(
    r"C:\Users\punee\Downloads\Lab Session Data (2).xlsx",
    sheet_name="marketing_campaign"
)

def label_encode(data, column):
    values = list(data[column].unique())

    mapping = {}

    for i in range(len(values)):
        mapping[values[i]] = i

    encoded = []

    for value in data[column]:
        encoded.append(mapping[value])

    return encoded


def one_hot_encode(data, column):
    values = list(data[column].unique())

    result = pd.DataFrame()

    for value in values:
        temp = []

        for item in data[column]:
            if item == value:
                temp.append(1)
            else:
                temp.append(0)

        result[column + "_" + str(value)] = temp

    return result


label = label_encode(df, "Education")
print(label[:10])

onehot = one_hot_encode(df, "Education")
print(onehot.head())