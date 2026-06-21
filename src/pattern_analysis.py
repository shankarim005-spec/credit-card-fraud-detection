import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv("C:/Users/SHANKARI/OneDrive/Desktop/Shankari Task 3/Shankari/creditcard/creditcard.csv")
# Histogram
plt.figure(figsize=(8,5))
sns.histplot(df['Amount'], bins=50)
plt.title("Transaction Amount Distribution")

plt.show()

# Amount Boxplot
plt.figure(figsize=(8,5))
sns.boxplot(x=df['Amount'])
plt.title("Amount Boxplot")

plt.show()

# Fraud vs Normal Count Plot
plt.figure(figsize=(8,5))
sns.countplot(x='Class', data=df)
plt.title("Fraud vs Normal Transactions")

plt.show()

# Amount vs Fraud Boxplot
plt.figure(figsize=(8,5))
sns.boxplot(x='Class', y='Amount', data=df)
plt.title("Amount vs Fraud")

plt.show()

# Pie Chart
plt.figure(figsize=(6,6))
df['Class'].value_counts().plot(
    kind='pie',
    autopct='%1.2f%%'
)
plt.ylabel("")
plt.title("Fraud Percentage Distribution")

plt.show()