import pandas as pd

df = pd.read_excel(
    r"C:\Users\punee\Downloads\Lab Session Data (2).xlsx",
    sheet_name="marketing_campaign"
)

print("Dataset Shape")
print(df.shape)

print("\nColumns")
print(df.columns)

print("\nData Types")
print(df.dtypes)

feature_type = {
    "ID": "Nominal",
    "Year_Birth": "Interval",
    "Education": "Ordinal",
    "Marital_Status": "Nominal",
    "Income": "Ratio",
    "Kidhome": "Ratio",
    "Teenhome": "Ratio",
    "Dt_Customer": "Interval",
    "Recency": "Ratio",
    "MntWines": "Ratio",
    "MntFruits": "Ratio",
    "MntMeatProducts": "Ratio",
    "MntFishProducts": "Ratio",
    "MntSweetProducts": "Ratio",
    "MntGoldProds": "Ratio",
    "NumDealsPurchases": "Ratio",
    "NumWebPurchases": "Ratio",
    "NumCatalogPurchases": "Ratio",
    "NumStorePurchases": "Ratio",
    "NumWebVisitsMonth": "Ratio",
    "AcceptedCmp3": "Nominal",
    "AcceptedCmp4": "Nominal",
    "AcceptedCmp5": "Nominal",
    "AcceptedCmp1": "Nominal",
    "AcceptedCmp2": "Nominal",
    "Complain": "Nominal",
    "Z_CostContact": "Ratio",
    "Z_Revenue": "Ratio",
    "Response": "Nominal"
}

print("\nFeature Types")

for i in feature_type:
    print(i, ":", feature_type[i])