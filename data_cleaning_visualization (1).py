import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

BASE = Path(__file__).resolve().parent
OUT = BASE / "outputs"
OUT.mkdir(exist_ok=True)

# 1. Load raw data
df = pd.read_csv(BASE / "raw_dataset.csv")
print("Original shape:", df.shape)
print("\nMissing values:\n", df.isnull().sum())

# 2. Remove duplicate rows
df = df.drop_duplicates()

# 3. Fill missing numeric values with the column median
numeric_cols = df.select_dtypes(include="number").columns
for col in numeric_cols:
    df[col] = df[col].fillna(df[col].median())

# 4. Handle outliers using the IQR method (cap values to IQR limits)
for col in numeric_cols:
    q1 = df[col].quantile(0.25)
    q3 = df[col].quantile(0.75)
    iqr = q3 - q1
    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr
    df[col] = df[col].clip(lower, upper)

# 5. Save cleaned dataset
df.to_csv(OUT / "cleaned_dataset.csv", index=False)
print("\nCleaned shape:", df.shape)
print("\nSummary:\n", df.describe(include="all"))

# 6. Visualization: average marks by department
plt.figure(figsize=(7, 4))
sns.barplot(data=df, x="Department", y="Marks", errorbar=None)
plt.title("Average Marks by Department")
plt.tight_layout()
plt.savefig(OUT / "average_marks_by_department.png", dpi=150)
plt.close()

# 7. Visualization: attendance distribution
plt.figure(figsize=(7, 4))
sns.histplot(data=df, x="Attendance", bins=6, kde=True)
plt.title("Attendance Distribution")
plt.tight_layout()
plt.savefig(OUT / "attendance_distribution.png", dpi=150)
plt.close()

# 8. Visualization: correlation heatmap
plt.figure(figsize=(6, 4))
sns.heatmap(df.select_dtypes(include="number").corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.savefig(OUT / "correlation_heatmap.png", dpi=150)
plt.close()

print("\nProject completed. Check the outputs folder.")
