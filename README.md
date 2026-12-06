# ISM2411 Capstone: Small-Business Loan Portfolio Analysis

## Capstone Presentation

**[Watch my capstone presentation on YouTube](https://www.youtube.com/watch?v=FC8H3Cc7YfU)**

## Project Overview

This project analyzes a dataset of 5,000 small-business loans to identify patterns in loan interest rates, loan status, and profitability across different industries.

The goal is to use Python and data analysis to find useful information that could help a lending company make better business decisions.

## Business Questions

1. Is there a relationship between credit scores and interest rates?
2. Does loan status vary across different industries?
3. Do some industries generate higher profits from their loans than others?

## Data Cleaning

The original dataset contained 5,000 loan records. I cleaned the data by:

- Removing duplicate records.
- Handling missing values.
- Converting loan amounts and profits into numeric values.
- Standardizing industry names.
- Cleaning and formatting application dates.

After cleaning, **4,910 records** remained.

## Key Findings

**1. Credit Scores and Interest Rates**

There was a strong negative relationship between credit scores and interest rates. The correlation coefficient was **-0.943**, meaning that borrowers with higher credit scores generally had lower interest rates.

**2. Loan Status Across Industries**

Restaurants had the highest default rate at approximately **19.88%**, compared with Healthcare at approximately **5.06%**.

**3. Profitability Across Industries**

Technology had the highest average profit at approximately **$3,184.78**, while Restaurants had the lowest average profit at approximately **-$6,709.59**.

## Visualizations

The project generates the following charts:

- `charts/credit_scores_interest_rates.png`
- `charts/loan_status_by_industry.png`
- `charts/average_profit_by_industry.png`

## How to Run the Project

1. Download or clone this repository.
2. Make sure Python and the required libraries are installed.
3. Open the project folder in VS Code.
4. Run the following command in the terminal:

```bash
python capstone_finance.py
```

The script cleans the original dataset, performs the analysis, and generates the charts and results files.

## Technologies Used

- Python
- Pandas
- Matplotlib
- Seaborn

## Author

Logan Munn