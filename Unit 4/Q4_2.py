# Name: Priya Jain
# Roll Number: 11030
# Unit: 4
# Question Number: 4.2
# Program: Structured Data ETL Pipeline

import csv
import json
import xml.etree.ElementTree as ET
import statistics

# Step 1: Create sample CSV file

students = [
    [101, "Amit", "IT", 85, "Pass"],
    [102, "Priya", "CSE", 92, "Pass"],
    [103, "Rahul", "IT", 65, "Pass"],
    [104, "Sneha", "ECE", 78, "Pass"],
    [105, "Riya", "CSE", 95, "Pass"],
    [106, "Karan", "IT", 45, "Pass"],
    [107, "Neha", "ECE", 88, "Pass"],
    [108, "Arjun", "CSE", 35, "Fail"],
    [109, "Pooja", "IT", 72, "Pass"],
    [110, "Rohit", "ECE", 55, "Pass"]
]

with open("students.csv", "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow(
        ["ID", "Name", "Branch", "Score", "Status"]
    )

    writer.writerows(students)

print("students.csv created successfully!")

# Step 2: Read CSV file

records = []

with open("students.csv", "r") as file:

    reader = csv.DictReader(file)

    for row in reader:

        row["ID"] = int(row["ID"])
        row["Score"] = int(row["Score"])

        records.append(row)

# Step 3: Calculate statistics

scores = [student["Score"] for student in records]

print("\n========== SUMMARY STATISTICS ==========")

print("Total Students:", len(records))
print("Average Score:", round(statistics.mean(scores), 2))
print("Minimum Score:", min(scores))
print("Maximum Score:", max(scores))

# Group-wise statistics

branches = set(student["Branch"] for student in records)

for branch in sorted(branches):

    branch_scores = [
        student["Score"]
        for student in records
        if student["Branch"] == branch
    ]

    print("\nBranch:", branch)
    print("Count:", len(branch_scores))
    print("Average:", round(statistics.mean(branch_scores), 2))
    print("Minimum:", min(branch_scores))
    print("Maximum:", max(branch_scores))

# Step 4: Filter students scoring 60 or above

filtered_records = [
    student for student in records
    if student["Score"] >= 60
]

# Step 5: Export JSON

with open("students.json", "w") as file:

    json.dump(filtered_records, file, indent=4)

print("\nstudents.json created successfully!")

# Step 6: Export XML

root = ET.Element("Students")

for student in filtered_records:

    student_element = ET.SubElement(root, "Student")

    for key, value in student.items():

        element = ET.SubElement(student_element, key)
        element.text = str(value)

tree = ET.ElementTree(root)

ET.indent(tree, space="    ")

tree.write("students.xml", encoding="utf-8", xml_declaration=True)

print("students.xml created successfully!")

# Step 7: Generate HTML Report

html_content = """
<html>
<head>
<title>Student Report</title>

<style>
body {
    font-family: Arial;
    margin: 30px;
}

table {
    border-collapse: collapse;
    width: 80%;
}

th, td {
    border: 1px solid black;
    padding: 10px;
    text-align: center;
}

th {
    background-color: lightblue;
}
</style>

</head>

<body>

<h2>Student Performance Report</h2>

<table>

<tr>
<th>ID</th>
<th>Name</th>
<th>Branch</th>
<th>Score</th>
<th>Status</th>
</tr>
"""

for student in filtered_records:

    html_content += f"""
    <tr>
    <td>{student['ID']}</td>
    <td>{student['Name']}</td>
    <td>{student['Branch']}</td>
    <td>{student['Score']}</td>
    <td>{student['Status']}</td>
    </tr>
    """

html_content += """
</table>
</body>
</html>
"""

with open("students.html", "w") as file:
    file.write(html_content)

print("students.html created successfully!")

print("\nETL Pipeline Completed Successfully!")