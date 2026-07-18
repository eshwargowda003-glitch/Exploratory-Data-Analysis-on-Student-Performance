import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# ======================================
# Create Output Folder
# ======================================

os.makedirs("outputs/charts", exist_ok=True)

# ======================================
# Load Dataset
# ======================================

df = pd.read_csv("dataset/cleaned_student_dataset.csv")

print("Dataset Loaded Successfully!")

plt.style.use("ggplot")

# ======================================
# 1. Final Score Distribution
# ======================================

plt.figure(figsize=(8,5))
plt.hist(df["Final_Score"], bins=15, edgecolor="black")
plt.title("Final Score Distribution")
plt.xlabel("Final Score")
plt.ylabel("Number of Students")
plt.savefig("outputs/charts/score_distribution.png")
plt.show()

# ======================================
# 2. Gender Distribution
# ======================================

plt.figure(figsize=(6,5))
df["Gender"].value_counts().plot(kind="bar")
plt.title("Gender Distribution")
plt.xlabel("Gender")
plt.ylabel("Count")
plt.savefig("outputs/charts/gender_distribution.png")
plt.show()

# ======================================
# 3. Attendance Distribution
# ======================================

plt.figure(figsize=(8,5))
plt.hist(df["Attendance_Percent"], bins=10, edgecolor="black")
plt.title("Attendance Distribution")
plt.xlabel("Attendance (%)")
plt.ylabel("Students")
plt.savefig("outputs/charts/attendance_distribution.png")
plt.show()

# ======================================
# 4. Study Hours Distribution
# ======================================

plt.figure(figsize=(8,5))
plt.hist(df["Study_Hours_Per_Day"], bins=10, edgecolor="black")
plt.title("Study Hours Distribution")
plt.xlabel("Study Hours")
plt.ylabel("Students")
plt.savefig("outputs/charts/study_hours_distribution.png")
plt.show()

# ======================================
# 5. Sleep Hours Distribution
# ======================================

plt.figure(figsize=(8,5))
plt.hist(df["Sleep_Hours"], bins=10, edgecolor="black")
plt.title("Sleep Hours Distribution")
plt.xlabel("Sleep Hours")
plt.ylabel("Students")
plt.savefig("outputs/charts/sleep_hours_distribution.png")
plt.show()

# ======================================
# 6. Internet Access
# ======================================

plt.figure(figsize=(6,5))
df["Internet_Access"].value_counts().plot(kind="pie", autopct="%1.1f%%")
plt.title("Internet Access")
plt.ylabel("")
plt.savefig("outputs/charts/internet_access.png")
plt.show()

# ======================================
# 7. Extracurricular Activities
# ======================================

plt.figure(figsize=(6,5))
df["Extracurricular_Activities"].value_counts().plot(kind="bar")
plt.title("Extracurricular Activities")
plt.savefig("outputs/charts/extracurricular_activities.png")
plt.show()

# ======================================
# 8. Study Hours vs Final Score
# ======================================

plt.figure(figsize=(8,5))
plt.scatter(df["Study_Hours_Per_Day"], df["Final_Score"], alpha=0.5)
plt.title("Study Hours vs Final Score")
plt.xlabel("Study Hours")
plt.ylabel("Final Score")
plt.savefig("outputs/charts/study_hours_vs_score.png")
plt.show()

# ======================================
# 9. Attendance vs Final Score
# ======================================

plt.figure(figsize=(8,5))
plt.scatter(df["Attendance_Percent"], df["Final_Score"], alpha=0.5)
plt.title("Attendance vs Final Score")
plt.xlabel("Attendance")
plt.ylabel("Final Score")
plt.savefig("outputs/charts/attendance_vs_score.png")
plt.show()

# ======================================
# 10. Box Plot
# ======================================

plt.figure(figsize=(6,5))
sns.boxplot(y=df["Final_Score"])
plt.title("Box Plot of Final Score")
plt.savefig("outputs/charts/boxplot_scores.png")
plt.show()

# ======================================
# 11. Pair Plot
# ======================================

sns.pairplot(df[[
    "Study_Hours_Per_Day",
    "Attendance_Percent",
    "Previous_Score",
    "Final_Score"
]])

plt.savefig("outputs/charts/pairplot.png")
plt.close()

# ======================================
# 12. Correlation Heatmap
# ======================================

plt.figure(figsize=(10,8))
sns.heatmap(df.corr(numeric_only=True),
            annot=True,
            cmap="coolwarm")

plt.title("Correlation Heatmap")
plt.savefig("outputs/charts/correlation_heatmap.png")
plt.show()

# ======================================
# 13. Feature Relationship
# ======================================

correlation = df.corr(numeric_only=True)["Final_Score"].sort_values(ascending=False)

plt.figure(figsize=(8,6))
correlation.plot(kind="bar")
plt.title("Feature Correlation with Final Score")
plt.ylabel("Correlation")
plt.savefig("outputs/charts/feature_relationship.png")
plt.show()

print("\nAll Visualizations Generated Successfully!")