
"""
ISM2411 Capstone - Small-Business Loan Portfolio
Author: Logan Munn
Date: November 29, 2026

AI Disclosure: AI assistance was used to help write and
troubleshoot Python cleaning code and explain pandas syntax.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ── 1. LOAD ──────────────────────────────────────────────

DATA_FILE = "data/capstone_finance.csv"

df = pd.read_csv(DATA_FILE)

print("Raw shape:", df.shape)
print(df.head())
df.info()

print("\nMissing values before cleaning:")
print(df.isnull().sum())

print("\nDescriptive statistics:")
print(df.describe())


# ── 2. CLEAN ─────────────────────────────────────────────

# Standardize column names
df.columns = df.columns.str.lower().str.replace(" ", "_")

# Remove exact duplicate rows
# Reason: duplicate records would count the same loan more than once
df = df.drop_duplicates()

# Convert application dates into datetime format
# Invalid dates such as TBD and impossible dates become NaT
df["application_date"] = pd.to_datetime(
    df["application_date"],
    format="mixed",
    errors="coerce"
)

# Remove rows with missing or invalid application dates
# Reason: loans without valid dates cannot be analyzed by application date
df = df.dropna(subset=["application_date"])

# Convert loan amounts from text to numeric values
# Remove dollar signs and commas
df["loan_amount"] = (
    df["loan_amount"]
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
    .astype(float)
)

# Convert profit from text to numeric values
# Preserve negative values because they represent financial losses
df["profit"] = (
    df["profit"]
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
    .astype(float)
)

# Fill missing regions with Unknown
# Reason: keeping these loans avoids unnecessary data loss
df["region"] = df["region"].fillna("Unknown")

# Fill missing credit scores with the median
# Reason: the median provides a representative replacement
df["credit_score"] = df["credit_score"].fillna(
    df["credit_score"].median()
)

# Replace impossible employee counts with the median
# Calculate the median without including the invalid value 9999
employee_median = df.loc[
    df["employees"] != 9999, "employees"
].median()

df["employees"] = df["employees"].replace(
    9999, employee_median
)

# Standardize industry names by removing spaces and fixing capitalization
df["industry"] = df["industry"].str.strip().str.title()

# Correct industry spelling errors
df["industry"] = df["industry"].replace({
    "Resturants": "Restaurants",
    "Constrction": "Construction"
})

# ── CLEANING RESULTS ─────────────────────────────────────

print("\nClean shape:", df.shape)

print("\nMissing values after cleaning:")
print(df.isnull().sum())

print("\nIndustry categories:")
print(df["industry"].value_counts())

print("\nDuplicate rows remaining:", df.duplicated().sum())

print("\nFinal descriptive statistics:")
print(df.describe())

# Save the cleaned dataset
df.to_csv("data/clean_data.csv", index=False)

print("\nCleaning complete. Clean data saved.")
