import pandas as pd
import os

# ======================================
# Create Report Folder
# ======================================

os.makedirs("outputs/reports", exist_ok=True)

# ======================================
# Load Clean Dataset
# ======================================

df = pd.read_csv("dataset/cleaned_student_dataset.csv")

print("="*60)
print("STATISTICAL ANALYSIS")
print("="*60)

# ======================================
# Basic Information
# ======================================

print("\nDataset Shape")
print(df.shape)

print("\nColumns")
print(df.columns.tolist())

# ======================================
# Mean
# ======================================

print("\nMean\n")
print(df.mean(numeric_only=True))

# ======================================
# Median
# ======================================

print("\nMedian\n")
print(df.median(numeric_only=True))

# ======================================
# Mode
# ======================================

print("\nMode\n")
print(df.mode().iloc[0])

# ======================================
# Standard Deviation
# ======================================

print("\nStandard Deviation\n")
print(df.std(numeric_only=True))

# ======================================
# Variance
# ======================================

print("\nVariance\n")
print(df.var(numeric_only=True))

# ======================================
# Minimum Values
# ======================================

print("\nMinimum Values\n")
print(df.min())

# ======================================
# Maximum Values
# ======================================

print("\nMaximum Values\n")
print(df.max())

# ======================================
# Quartiles
# ======================================

print("\nQuartiles\n")
print(df.quantile([0.25,0.50,0.75], numeric_only=True))

# ======================================
# Complete Summary
# ======================================

summary = df.describe(include="all")

print("\nComplete Summary\n")
print(summary)

# ======================================
# Save Report
# ======================================

with open("outputs/reports/statistical_summary.txt","w") as file:

    file.write("EXPLORATORY DATA ANALYSIS REPORT\n")
    file.write("="*60 + "\n\n")

    file.write("Dataset Shape\n")
    file.write(str(df.shape))
    file.write("\n\n")

    file.write("Mean\n")
    file.write(str(df.mean(numeric_only=True)))
    file.write("\n\n")

    file.write("Median\n")
    file.write(str(df.median(numeric_only=True)))
    file.write("\n\n")

    file.write("Mode\n")
    file.write(str(df.mode().iloc[0]))
    file.write("\n\n")

    file.write("Standard Deviation\n")
    file.write(str(df.std(numeric_only=True)))
    file.write("\n\n")

    file.write("Variance\n")
    file.write(str(df.var(numeric_only=True)))
    file.write("\n\n")

    file.write("Minimum Values\n")
    file.write(str(df.min()))
    file.write("\n\n")

    file.write("Maximum Values\n")
    file.write(str(df.max()))
    file.write("\n\n")

    file.write("Quartiles\n")
    file.write(str(df.quantile([0.25,0.50,0.75], numeric_only=True)))
    file.write("\n\n")

    file.write("Complete Summary\n")
    file.write(str(summary))

print("\nStatistical Summary Saved Successfully!")