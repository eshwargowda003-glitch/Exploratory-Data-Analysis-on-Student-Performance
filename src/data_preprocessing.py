import pandas as pd
from sklearn.preprocessing import LabelEncoder
import os

# ======================================
# Create Dataset Folder
# ======================================

os.makedirs("dataset", exist_ok=True)

# ======================================
# Load Dataset
# ======================================

df = pd.read_excel("dataset/Student_Performance_Dataset_2500.xlsx")

print("="*60)
print("DATASET LOADED SUCCESSFULLY")
print("="*60)

# ======================================
# First 5 Records
# ======================================

print("\nFirst 5 Records\n")
print(df.head())

# ======================================
# Dataset Shape
# ======================================

print("\nDataset Shape")
print(df.shape)

# ======================================
# Dataset Information
# ======================================

print("\nDataset Information\n")
df.info()

# ======================================
# Statistical Summary
# ======================================

print("\nStatistical Summary\n")
print(df.describe())

# ======================================
# Missing Values
# ======================================

print("\nMissing Values\n")
print(df.isnull().sum())

# Fill Missing Values (if any)
df.fillna(df.mean(numeric_only=True), inplace=True)

# ======================================
# Duplicate Records
# ======================================

duplicates = df.duplicated().sum()

print("\nDuplicate Records :", duplicates)

df.drop_duplicates(inplace=True)

# ======================================
# Encode Categorical Columns
# ======================================

encoder = LabelEncoder()

categorical = df.select_dtypes(include="object").columns

for column in categorical:
    df[column] = encoder.fit_transform(df[column])

print("\nCategorical Columns Encoded Successfully")

# ======================================
# Save Clean Dataset
# ======================================

df.to_csv("dataset/cleaned_student_dataset.csv", index=False)

print("\nClean Dataset Saved Successfully!")

print("\nFinal Shape :", df.shape)