import os

save_path = "C:/Users/SHANKARI/OneDrive/Desktop/Shankari Task 3/Shankari/images"
os.makedirs(save_path, exist_ok=True)

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

# Load Dataset
df = pd.read_csv("C:/Users/SHANKARI/OneDrive/Desktop/Shankari Task 3/Shankari/creditcard/creditcard.csv")

# Phase 1 - Data Understanding
print("\nColumns:")
print(df.columns)

print("\nFirst 5 Rows:")
print(df.head())

print("\nShape:")
print(df.shape)

print("\nDataset Info:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())

print("\nDescriptive Statistics:")
print(df.describe())