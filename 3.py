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


new_df = df.copy()

categorical = new_df.select_dtypes(include="object").columns

for col in categorical:
    if new_df[col].nunique() <= 5:
        temp = one_hot_encode(new_df, col)
        new_df = new_df.drop(col, axis=1)
        new_df = pd.concat([new_df, temp], axis=1)
    else:
        new_df[col] = label_encode(new_df, col)

print("Original Shape :", df.shape)
print("New Shape :", new_df.shape)

print("\nEncoded Dataset")
print(new_df.head())