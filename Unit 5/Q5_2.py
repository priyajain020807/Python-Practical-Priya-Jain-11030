# Name: Priya Jain
# Roll Number: 11030
# Unit: 5
# Question: 5.2

import pandas as pd
import matplotlib.pyplot as plt

# Creating student dataset
data = {
    "Name": [
        "Aman", "Riya", "Rahul", "Priya", "Neha",
        "Karan", "Simran", "Arjun", "Pooja", "Rohit",
        "Anjali", "Vikas", "Sneha", "Amit", "Kavya",
        "Raj", "Meena", "Sahil", "Tina", "Varun"
    ],

    "Python": [
        85, 90, 78, 95, 88, 70, 92, 65, 80, 75,
        89, 68, 94, 72, 86, 79, 91, 60, 83, 76
    ],

    "Statistics": [
        80, 85, 75, 92, 84, 72, 88, 68, 79, 70,
        86, 65, 90, 74, 82, 77, 89, 62, 81, 73
    ],

    "AI": [
        90, 88, 82, 96, 85, 75, 94, 70, 84, 78,
        91, 69, 95, 76, 87, 80, 93, 65, 86, 74
    ],

    "Java": [
        78, 82, 70, 90, 80, 68, 85, 60, 75, 72,
        84, 64, 89, 70, 79, 74, 86, 58, 80, 71
    ],

    "English": [
        88, 92, 80, 94, 86, 76, 90, 72, 82, 78,
        87, 70, 93, 75, 85, 81, 91, 68, 84, 77
    ]
}

# Creating DataFrame
df = pd.DataFrame(data)

subjects = [
    "Python", "Statistics", "AI", "Java", "English"
]

# Calculating total marks
df["Total"] = df[subjects].sum(axis=1)

# Calculating percentage
df["Percentage"] = df["Total"] / 5

# Calculating grades
def calculate_grade(p):
    if p >= 90:
        return "A"
    elif p >= 80:
        return "B"
    elif p >= 70:
        return "C"
    elif p >= 60:
        return "D"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(calculate_grade)

print("========== STUDENT PERFORMANCE ==========")
print(df.to_string(index=False))

# Subject averages
averages = df[subjects].mean()

print("\n========== SUBJECT WISE AVERAGE ==========")
print(averages)

# Grade distribution
grade_counts = df["Grade"].value_counts().sort_index()

print("\n========== GRADE DISTRIBUTION ==========")
print(grade_counts)

# ---------------------------------
# CHART 1: BAR CHART
# ---------------------------------

plt.figure(figsize=(9, 5))

averages.plot(
    kind="bar",
    title="Average Marks in Each Subject"
)

plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.grid(axis="y")

plt.tight_layout()
plt.savefig("subject_average.png", dpi=300)
plt.show()

# ---------------------------------
# CHART 2: PIE CHART
# ---------------------------------

plt.figure(figsize=(7, 7))

explode = [
    0.1 if grade == grade_counts.idxmax() else 0
    for grade in grade_counts.index
]

plt.pie(
    grade_counts,
    labels=grade_counts.index,
    autopct="%1.1f%%",
    explode=explode,
    startangle=90
)

plt.title("Student Grade Distribution")
plt.legend(title="Grades")

plt.savefig("grade_distribution.png", dpi=300)
plt.show()

# ---------------------------------
# CHART 3: HISTOGRAM
# ---------------------------------

plt.figure(figsize=(9, 5))

plt.hist(
    df["Percentage"],
    bins=6,
    edgecolor="black"
)

plt.title("Student Percentage Distribution")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")

plt.grid(axis="y")

plt.savefig("percentage_histogram.png", dpi=300)
plt.show()

# Saving student data
df.to_csv("student_performance.csv", index=False)

print("\nAll charts and student report saved successfully!")