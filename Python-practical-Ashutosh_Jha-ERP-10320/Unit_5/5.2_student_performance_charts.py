# Name: Ashutosh Jha
# Roll Number: ERP-10320
# Unit: 5
# Question: 5.2

import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": [f"Student{i}" for i in range(1, 21)],
    "English": [78, 85, 67, 92, 56, 73, 88, 61, 95, 70, 82, 59, 76, 90, 64, 84, 71, 68, 93, 75],
    "Python":  [82, 91, 72, 89, 60, 78, 94, 65, 96, 74, 85, 62, 80, 92, 69, 87, 77, 70, 95, 81],
    "Accounts": [75, 88, 69, 94, 58, 71, 90, 63, 93, 72, 84, 57, 79, 91, 66, 86, 73, 68, 97, 78],
    "Economics": [80, 86, 70, 91, 62, 75, 89, 67, 94, 76, 83, 60, 78, 88, 68, 85, 74, 72, 92, 79],
    "Business": [84, 90, 74, 95, 65, 79, 92, 69, 98, 77, 87, 63, 82, 93, 71, 89, 76, 73, 96, 83]
}
df = pd.DataFrame(data)
subjects = ["English", "Python", "Accounts", "Economics", "Business"]

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)
df["Grade"] = pd.cut(
    df["Percentage"],
    bins=[-1, 39, 49, 59, 69, 100],
    labels=["F", "D", "C", "B", "A"]
)

averages = df[subjects].mean()
print("--- SUBJECT AVERAGES ---")
print(averages)
print("\n--- STUDENT RESULTS ---")
print(df[["Name", "Total", "Percentage", "Grade"]])
print("\nGrade counts:")
print(df["Grade"].value_counts())

# 1. Bar chart: subject averages with value labels.
fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(subjects, averages)
ax.set_title("Average Marks by Subject")
ax.set_ylabel("Average Marks")
ax.set_ylim(0, 100)
ax.grid(axis="y", linestyle="--", alpha=0.5)
ax.bar_label(bars, fmt="%.1f")
fig.tight_layout()
fig.savefig("subject_average_bar.png", dpi=300)
plt.close(fig)

# 2. Pie chart: grade distribution; explode the largest slice.
grade_counts = df["Grade"].value_counts().sort_index()
largest_index = grade_counts.values.argmax()
explode = [0.1 if i == largest_index else 0 for i in range(len(grade_counts))]
fig, ax = plt.subplots(figsize=(7, 6))
ax.pie(grade_counts.values, labels=grade_counts.index, autopct="%1.1f%%",
       explode=explode, startangle=90)
ax.set_title("Student Grade Distribution")
fig.tight_layout()
fig.savefig("grade_distribution_pie.png", dpi=300)
plt.close(fig)

# 3. Histogram: overall percentage distribution.
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=6, edgecolor="black")
ax.set_title("Distribution of Overall Percentages")
ax.set_xlabel("Percentage")
ax.set_ylabel("Number of Students")
ax.grid(axis="y", linestyle="--", alpha=0.5)
fig.tight_layout()
fig.savefig("overall_percentage_histogram.png", dpi=300)
plt.close(fig)

df.to_csv("student_performance.csv", index=False)
print("\nSaved three chart PNG files and student_performance.csv")
