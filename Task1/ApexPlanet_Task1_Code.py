import pandas as pd
import numpy as np
from pathlib import Path

# 1. Upload and load the dataset
df = pd.read_excel("ApexPlanet_Dataset.xlsx")


print("\nDataset loaded successfully!")

# 2. Explore the dataset
print("\nFirst five rows:")
print(df.head())

print("\nLast five rows:")
print(df.tail())

print("\nDataset shape:")
print(df.shape)

print("\nColumn names:")
print(df.columns.tolist())

print("\nDataset information:")
df.info()

print("\nNumerical summary:")
print(df.describe())

print("\nCategorical summary:")
print(df.describe(include="object"))

# 3. Create Data Dictionary
data_dictionary = pd.DataFrame({
    "Column Name": df.columns,
    "Data Type": [str(df[col].dtype) for col in df.columns],
    "Non-Null Values": [df[col].count() for col in df.columns],
    "Missing Values": [df[col].isnull().sum() for col in df.columns],
    "Unique Values": [df[col].nunique() for col in df.columns],
    "Sample Values": [
        ", ".join(df[col].dropna().astype(str).unique()[:3])
        for col in df.columns
    ]
})

print("\nData Dictionary:")
print(data_dictionary)

data_dictionary.to_excel("ApexPlanet_Data_Dictionary.xlsx", index=False)

# 4. Data Quality Assessment
print("\nMissing values:")
print(df.isnull().sum())

print("\nExact duplicate rows:")
print(df.duplicated().sum())

if "Order_ID" in df.columns:
    print("\nRepeated Order_ID records:")
    print(
        df[df["Order_ID"].duplicated(keep=False)]
        .sort_values("Order_ID")
    )

print("\nColumn data types:")
print(df.dtypes)

print("\nUnique values in text columns:")
for col in df.select_dtypes(include="object").columns:
    print(f"\n{col}:")
    print(df[col].dropna().unique())

print("\nOutlier assessment using IQR:")
for col in df.select_dtypes(include=np.number).columns:
    q1 = df[col].quantile(0.25)
    q3 = df[col].quantile(0.75)
    iqr = q3 - q1

    lower_limit = q1 - 1.5 * iqr
    upper_limit = q3 + 1.5 * iqr

    outlier_count = (
        (df[col] < lower_limit) | (df[col] > upper_limit)
    ).sum()

    print(f"{col}: {outlier_count} potential outliers")

# Check sales calculation
required_columns = {"Quantity", "Unit_Price", "Total_Sales"}

if required_columns.issubset(df.columns):
    expected_sales = df["Quantity"] * df["Unit_Price"]

    mismatch_count = (
        ~np.isclose(
            df["Total_Sales"],
            expected_sales,
            atol=0.02,
            equal_nan=True
        )
    ).sum()

    print("\nSales calculation mismatches:", mismatch_count)

# 5. Data Cleaning and Transformation
cleaned_df = df.copy()

if "Age" in cleaned_df.columns:
    cleaned_df["Age"] = cleaned_df["Age"].fillna(
        cleaned_df["Age"].median()
    )

if "City" in cleaned_df.columns:
    city_mode = cleaned_df["City"].mode(dropna=True)

    if not city_mode.empty:
        cleaned_df["City"] = cleaned_df["City"].fillna(
            city_mode.iloc[0]
        )

# Remove exact duplicate rows
cleaned_df = cleaned_df.drop_duplicates()

# Standardize text values
for col in cleaned_df.select_dtypes(include="object").columns:
    cleaned_df[col] = cleaned_df[col].astype("string").str.strip()

# Convert Order_Date into datetime
if "Order_Date" in cleaned_df.columns:
    cleaned_df["Order_Date"] = pd.to_datetime(
        cleaned_df["Order_Date"],
        errors="coerce"
    )

# 6. Check and export cleaned dataset
print("\nCleaned dataset information:")
cleaned_df.info()

print("\nMissing values after cleaning:")
print(cleaned_df.isnull().sum())

print("\nDuplicate rows after cleaning:")
print(cleaned_df.duplicated().sum())

cleaned_df.to_excel(
    "ApexPlanet_Cleaned_Dataset.xlsx",
    index=False
)

print("\nTask 1 processing completed!")

print("Original shape:", df.shape)
print("Cleaned shape:", cleaned_df.shape)

print("\nGenerated Files:")
print("1. ApexPlanet_Data_Dictionary.xlsx")
print("2. ApexPlanet_Cleaned_Dataset.xlsx")
