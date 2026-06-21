import pandas as pd

df = pd.read_csv("C:/Users/SHANKARI/OneDrive/Desktop/Shankari Task 3/Shankari/creditcard/creditcard.csv")
from scipy.stats import ttest_ind

fraud = df[df['Class']==1]['Amount']
normal = df[df['Class']==0]['Amount']

t_stat, p_value = ttest_ind(
    fraud,
    normal,
    equal_var=False
)

print("T-statistic:", t_stat)
print("P-value:", p_value)