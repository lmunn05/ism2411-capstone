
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


# ==========================================================
# 4. DESCRIPTIVE SUMMARY
# ==========================================================

print("\nDescriptive statistics:")
print(df.describe())

print("\nLoan counts by industry:")
print(df["industry"].value_counts())


# ==========================================================
# 5. BUSINESS QUESTION 1
# Is there a relationship between credit scores and interest rates?
# ==========================================================

print("\nQUESTION 1: Credit Scores and Interest Rates")

# Calculate the correlation between credit scores and interest rates
credit_interest = df[
    ["credit_score", "interest_rate"]
].corr()

print("\nCorrelation results:")
print(credit_interest)

# Create a scatter plot
plt.figure(figsize=(9, 6))

sns.scatterplot(
    data=df,
    x="credit_score",
    y="interest_rate",
    alpha=0.5
)

plt.title("Credit Scores and Interest Rates")
plt.xlabel("Credit Score")
plt.ylabel("Interest Rate (%)")
plt.tight_layout()

plt.savefig("charts/credit_scores_interest_rates.png")
plt.show()
plt.close()

# Review the correlation and chart, then write your finding.


# ==========================================================
# 6. BUSINESS QUESTION 2
# Does loan status vary across different industries?
# ==========================================================

print("\nQUESTION 2: Loan Status by Industry")

# Calculate the percentage of each loan status within each industry
loan_status = pd.crosstab(
    df["industry"],
    df["loan_status"],
    normalize="index"
) * 100

loan_status = loan_status.round(2)

print("\nLoan status percentages by industry:")
print(loan_status)

# Create a stacked bar chart
plt.figure(figsize=(10, 6))

loan_status.plot(
    kind="bar",
    stacked=True,
    figsize=(10, 6)
)

plt.title("Loan Status by Industry")
plt.xlabel("Industry")
plt.ylabel("Percentage of Loans")
plt.xticks(rotation=45, ha="right")
plt.legend(title="Loan Status")
plt.tight_layout()

plt.savefig("charts/loan_status_by_industry.png")
plt.show()
plt.close()

# Review the percentages and chart, then write your finding.


# ==========================================================
# 7. BUSINESS QUESTION 3
# Do some industries generate higher profits from their loans?
# ==========================================================

print("\nQUESTION 3: Average Profit by Industry")

# Calculate average, median, and number of loans for each industry
industry_profit = df.groupby("industry")["profit"].agg(
    ["mean", "median", "count"]
)

industry_profit = industry_profit.sort_values(
    "mean",
    ascending=False
)

print("\nProfit results by industry:")
print(industry_profit)

# Create a bar chart
plt.figure(figsize=(10, 6))

industry_profit["mean"].plot(kind="bar")

plt.title("Average Profit by Industry")
plt.xlabel("Industry")
plt.ylabel("Average Profit ($)")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

plt.savefig("charts/average_profit_by_industry.png")
plt.show()
plt.close()

# Review the results and chart, then write your finding.


# ==========================================================
# 8. SAVE RESULTS
# ==========================================================

# Save the analysis tables for later review
credit_interest.to_csv("results/credit_interest.csv")
loan_status.to_csv("results/loan_status.csv")
industry_profit.to_csv("results/industry_profit.csv")

print("\n====================================")
print("CAPSTONE ANALYSIS COMPLETE")
print("====================================")

print("\nCleaned data saved:")
print("data/clean_data.csv")

print("\nAnalysis results saved:")
print("results/credit_interest.csv")
print("results/loan_status.csv")
print("results/industry_profit.csv")

print("\nCharts saved:")
print("charts/credit_scores_interest_rates.png")
print("charts/loan_status_by_industry.png")
print("charts/average_profit_by_industry.png")
