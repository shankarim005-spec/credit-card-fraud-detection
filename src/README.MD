# Credit Card Fraud Detection Using Statistical Signals

## 1. Problem Statement

Credit card fraud has become one of the major challenges faced by financial institutions worldwide. Fraudulent transactions can result in significant financial losses and security risks for both customers and organizations.

The objective of this project is to analyze credit card transaction data using statistical techniques and identify fraud signals based on transaction characteristics, anomaly detection methods, and statistical analysis.

---

## 2. Dataset Description

The dataset contains anonymized credit card transaction records collected from European cardholders.

### Dataset Information

* Total Transactions: 284,807
* Fraud Transactions: 492
* Normal Transactions: 284,315
* Fraud Percentage: 0.1727%

### Dataset Features

| Feature | Description                             |
| ------- | --------------------------------------- |
| Time    | Seconds elapsed between transactions    |
| V1–V28  | Anonymized transaction features         |
| Amount  | Transaction value                       |
| Class   | Fraud indicator (0 = Normal, 1 = Fraud) |

### Dataset Purpose

The dataset is used to identify suspicious transaction behavior and generate fraud signals using statistical techniques.

---

## 3. Statistical Methods

The following statistical techniques were used:

### Data Understanding

* Dataset Inspection
* Missing Value Analysis
* Duplicate Detection
* Data Distribution Study

### Descriptive Statistics

* Mean
* Median
* Standard Deviation
* Quartiles
* Percentiles

### Outlier Detection

* Box Plot Analysis
* Interquartile Range (IQR)
* Z-Score Analysis

### Pattern Analysis

* Correlation Heatmap
* Histograms
* Pie Charts
* Count Plots
* Box Plots

### Hypothesis Testing

* Independent Sample T-Test

---

## 4. Fraud Signal Findings

The following fraud indicators were identified:

### High Severity

1. High Transaction Amounts
2. Extreme Outlier Transactions
3. Abnormal Spending Patterns
4. Sudden Large Payments

### Medium Severity

5. Rare Fraudulent Transactions

### Key Findings

* Fraud transactions represent only 0.1727% of total transactions.
* High-value transactions are more likely to be associated with fraud.
* IQR analysis identified 31,904 outlier transactions.
* Z-score analysis identified 4,076 extreme transactions.
* Statistical testing confirmed a significant relationship between transaction amount and fraud occurrence.

---

## 5. Visual Analysis

The following visualizations were generated:

### Histogram

Displays transaction amount distribution.

### Box Plot

Identifies outliers and unusual transaction values.

### Fraud vs Normal Transaction Plot

Shows the distribution of fraudulent and legitimate transactions.

### Fraud Percentage Pie Chart

Displays fraud distribution within the dataset.

### Correlation Heatmap

Shows relationships between numerical variables.

### Transaction Amount vs Fraud Analysis

Compares transaction amounts between fraudulent and legitimate transactions.

Generated images are stored in the `images/` folder.

---

## 6. Business Recommendations

### Recommendation 1

Monitor high-value transactions in real time.

### Recommendation 2

Implement anomaly detection systems for identifying unusual transactions.

### Recommendation 3

Generate alerts for extreme outlier transactions.

### Recommendation 4

Apply additional verification for suspicious transaction amounts.

### Recommendation 5

Use risk-based authentication for high-risk transactions.

### Recommendation 6

Develop a fraud risk scoring system using transaction characteristics and statistical indicators.

---

## 7. Future Scope

Future improvements may include:

* Machine Learning-based fraud prediction models.
* Real-time fraud monitoring dashboards.
* Deep Learning-based fraud classification.
* Advanced anomaly detection systems.
* Automated fraud alert generation.
* AI-powered risk assessment systems.

---

## Project Structure

```text
TASK_03_Credit_Card_Fraud_Statistical_Signals/
│
├── data/
├── src/
├── notebook/
├── images/
├── reports/
├── README.md
└── requirements.txt
```

## Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn
* SciPy
* Jupyter Notebook

## Conclusion

This project demonstrates how statistical analysis can be used to identify fraud signals in credit card transactions. By combining descriptive statistics, outlier detection, pattern analysis, and hypothesis testing, valuable insights were generated to support fraud detection and financial risk management.

The analysis identified significant fraud indicators such as high transaction amounts, extreme outliers, and abnormal spending patterns. These findings can help organizations strengthen fraud prevention strategies and improve transaction security.
