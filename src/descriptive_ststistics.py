import pandas as pd

df = pd.read_csv("C:/Users/SHANKARI/OneDrive/Desktop/Shankari Task 3/Shankari/creditcard/creditcard.csv")

print("===== DESCRIPTIVE STATISTICAL ANALYSIS =====")
# Mean
mean_amount = df['Amount'].mean()
print("\nMean Transaction Amount:")
print(mean_amount)

# Median
median_amount = df['Amount'].median()
print("\nMedian Transaction Amount:")
print(median_amount)

# Standard Deviation
std_amount = df['Amount'].std()
print("\nStandard Deviation:")
print(std_amount)

# Quartiles
quartiles = df['Amount'].quantile([0.25, 0.50, 0.75])
print("\nQuartiles:")
print(quartiles)

# Percentiles
percentiles = df['Amount'].quantile([0.90, 0.95, 0.99])
print("\nPercentiles:")
print(percentiles)

# Complete Statistical Summary
print("\nStatistical Summary:")
print(df['Amount'].describe())