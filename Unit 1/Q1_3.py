# Name: Priya Jain
# Roll Number: 11030
# Unit: 1
# Question Number: 1.3
# Program: Immutable Student Gradebook Analytics

n = int(input("Enter number of students: "))

students = []

for i in range(n):

    print("\nEnter details for Student", i + 1)

    roll_no = int(input("Enter Roll Number: "))
    name = input("Enter Name: ")

    marks = []

    for j in range(4):
        mark = float(input("Enter marks for Subject " + str(j + 1) + ": "))

        if mark < 0 or mark > 100:
            print("Invalid marks! Enter marks between 0 and 100.")
            mark = float(input("Enter marks again: "))

        marks.append(mark)

    student = (roll_no, name, tuple(marks))

    students.append(student)

students = tuple(students)

print("\n========== STUDENT GRADEBOOK ==========")

results = []

for student in students:

    roll, name, marks = student

    total = sum(marks)
    percentage = total / 4

    if percentage >= 90:
        grade = "A"
    elif percentage >= 75:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "F"

    results.append((roll, name, total, percentage, grade))

    print("\nRoll Number:", roll)
    print("Name:", name)
    print("Marks:", marks)
    print("Total:", total)
    print("Percentage:", percentage, "%")
    print("Grade:", grade)

topper = max(results, key=lambda x: x[3])
lowest = min(results, key=lambda x: x[3])

print("\n========== CLASS PERFORMANCE ==========")

print("Class Topper:", topper[1])
print("Topper Percentage:", topper[3], "%")

print("Lowest Scorer:", lowest[1])
print("Lowest Percentage:", lowest[3], "%")

print("\n========== SUBJECT AVERAGES ==========")

for j in range(4):

    total_marks = sum(student[2][j] for student in students)

    average = total_marks / n

    print("Subject", j + 1, "Average:", round(average, 2))

# Students passing all subjects
passing_students = 0

for student in students:

    marks = student[2]

    if all(mark >= 40 for mark in marks):
        passing_students += 1

print("\nStudents Passing All Subjects:", passing_students)

# Rank students according to percentage
ranked_students = sorted(
    results,
    key=lambda x: x[3],
    reverse=True
)

# Create ranked tuple of student names
ranked_tuple = tuple(student[1] for student in ranked_students)

print("\n========== STUDENT RANKING ==========")

for rank, student in enumerate(ranked_students, start=1):

    print(
        rank,
        student[1],
        "-",
        student[3],
        "%",
        "- Grade:",
        student[4]
    )

print("\nRanked Tuple:", ranked_tuple)