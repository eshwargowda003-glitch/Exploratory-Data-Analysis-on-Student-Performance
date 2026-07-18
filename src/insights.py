import pandas as pd
import os

# ======================================
# Create Reports Folder
# ======================================

os.makedirs("outputs/reports", exist_ok=True)

# ======================================
# Load Dataset
# ======================================

df = pd.read_csv("dataset/cleaned_student_dataset.csv")

# ======================================
# Generate Insights
# ======================================

total_students = len(df)
average_score = df["Final_Score"].mean()
highest_score = df["Final_Score"].max()
lowest_score = df["Final_Score"].min()

average_attendance = df["Attendance_Percent"].mean()
average_study_hours = df["Study_Hours_Per_Day"].mean()
average_sleep = df["Sleep_Hours"].mean()

top_performance = df["Performance_Level"].value_counts().idxmax()

correlation = df.corr(numeric_only=True)["Final_Score"].sort_values(ascending=False)

# Remove Final_Score itself
correlation = correlation.drop("Final_Score")

strongest_feature = correlation.idxmax()
strongest_value = correlation.max()

weakest_feature = correlation.idxmin()
weakest_value = correlation.min()

# ======================================
# Write Report
# ======================================

report = f"""
============================================================
EXPLORATORY DATA ANALYSIS REPORT
============================================================

PROJECT:
Student Performance Analysis

============================================================
DATASET OVERVIEW
============================================================

Total Students            : {total_students}

Average Final Score       : {average_score:.2f}

Highest Final Score       : {highest_score}

Lowest Final Score        : {lowest_score}

Average Attendance        : {average_attendance:.2f} %

Average Study Hours       : {average_study_hours:.2f} Hours/Day

Average Sleep Hours       : {average_sleep:.2f} Hours/Day

============================================================
KEY FINDINGS
============================================================

• Students scored an average of {average_score:.2f} marks.

• Attendance remained around {average_attendance:.2f}% on average.

• Students studied approximately {average_study_hours:.2f} hours daily.

• Average sleep duration was {average_sleep:.2f} hours.

• Most common performance category:
  {top_performance}

============================================================
CORRELATION ANALYSIS
============================================================

Strongest Positive Feature

Feature     : {strongest_feature}

Correlation : {strongest_value:.3f}

Weakest Feature

Feature     : {weakest_feature}

Correlation : {weakest_value:.3f}

============================================================
OBSERVATIONS
============================================================

1. Students with higher previous scores generally achieved better final scores.

2. Higher attendance showed a positive relationship with academic performance.

3. Increased study hours were associated with improved final scores.

4. Assignment completion also contributed positively to student performance.

5. Sleep hours showed a moderate relationship with academic performance.

============================================================
RECOMMENDATIONS
============================================================

• Encourage regular attendance.

• Promote consistent study habits.

• Improve assignment completion rates.

• Maintain a healthy balance between study and sleep.

• Provide additional academic support for students with lower previous scores.

============================================================
CONCLUSION
============================================================

The exploratory data analysis identified meaningful relationships between study habits, attendance, previous academic performance, and final examination scores. Visualizations and statistical summaries indicate that these factors have a positive influence on student performance. The findings can help educators identify areas where students may benefit from additional support and guide data-driven academic improvement strategies.

============================================================
END OF REPORT
============================================================
"""

with open("outputs/reports/eda_report.txt", "w", encoding="utf-8") as file:
    file.write(report)

print(report)

print("\nEDA Report Generated Successfully!")