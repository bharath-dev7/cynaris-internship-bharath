import pandas as pd
import os

df = pd.read_csv("Hypertension-risk-model-main.csv")  
print(df.shape)
print(df.dtypes)
print(df.head())

# Filter: rows where Risk is 1
high_risk = df[df["Risk"] == 1]

# GroupBy: average age by Risk
avg_age = df.groupby("Risk")["age"].mean()

# Merge: add gender text (0 = Female, 1 = Male)
labels = pd.DataFrame({"male": [0, 1], "gender": ["Female", "Male"]})
merged = pd.merge(df, labels, on="male")

# # Pivot Table: average sysBP by gender and smoking status
pivot = pd.pivot_table(merged, values="sysBP", index="gender", columns="currentSmoker", aggfunc="mean")

# # 3. Export to CSV and Parquet & compare sizes
df.to_csv("cleaned.csv", index=False)
df.to_parquet("cleaned.parquet", index=False)

print("CSV bytes:", os.path.getsize("cleaned.csv"))
print("Parquet bytes:", os.path.getsize("cleaned.parquet"))