import pandas as pd
import numpy as np

# Load Excel file
df = pd.read_excel("SuperStoreUS-2015.xlsx", sheet_name="Orders")

print("🔍 Initial Data Info:")
print(df.info())
print(df.head())


# 1. Missing Value Check
print("\n Missing Values:")
print(df.isnull().sum())

# Drop rows with missing values
df = df.dropna()


# 2. Duplicate Check

print("\n Duplicate Rows:", df.duplicated().sum())

# Drop duplicates
df = df.drop_duplicates()


# 3. Data Type Fix

for col in df.columns:
    try:
        df[col] = pd.to_numeric(df[col])
    except:
        pass


# 4. Standardization

for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].str.strip()
    df[col] = df[col].str.lower()


# 5. Final Check
print("\n Cleaned Data Info:")
print(df.info())


# 6. Save Clean Data (Excel)

df.to_excel("clean_superstore.xlsx", index=False)

print("\n Data cleaning complete!")