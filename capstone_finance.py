
"""
ISM2411 Capstone: Small-Business Loan Portfolio Analysis
Author: Logan Munn
Date: November 29, 2026

Business Questions:
1. To be determined.
2. To be determined.
3. To be determined.

AI Disclosure: AI assistance was used for Python syntax,
code structure, and troubleshooting.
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

print(df.isnull().sum())

print(df.describe())
