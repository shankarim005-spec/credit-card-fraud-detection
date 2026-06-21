import pandas as pd
from scipy.stats import zscore
df = pd.read_csv("C:/Users/SHANKARI/OneDrive/Desktop/Shankari Task 3/Shankari/creditcard/creditcard.csv")

Q1 = df['Amount'].quantile(0.25)
Q3 = df['Amount'].quantile(0.75)

IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

outliers = df[(df['Amount'] < lower) | (df['Amount'] > upper)]

print("Outliers:", len(outliers))
from scipy.stats import zscore

df['zscore'] = zscore(df['Amount'])

outliers_z = df[abs(df['zscore']) > 3]

print("Z-score Outliers:", len(outliers_z))