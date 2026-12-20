# Name: Priya Jain
# Roll Number: 11030
# Unit: 4
# Question Number: 4.1
# Program: Multi-File Log Analyzer & Report Generator

import re
from collections import Counter
from datetime import datetime

# Step 1: Generate sample server log file
logs = [
    "2026-12-20 09:00:00 INFO Server started successfully",
    "2026-12-20 09:01:00 INFO User login successful",
    "2026-12-20 09:02:00 WARNING High memory usage detected",
    "2026-12-20 09:03:00 ERROR Database connection failed",
    "2026-12-20 09:04:00 INFO Request processed successfully",
    "2026-12-20 09:05:00 INFO Server running normally",
    "2026-12-20 09:06:00 WARNING Disk space running low",
    "2026-12-20 09:07:00 ERROR File not found",
    "2026-12-20 09:08:00 INFO Backup completed",
    "2026-12-20 09:09:00 INFO User logout successful",
    "2026-12-20 09:10:00 WARNING Network delay detected",
    "2026-12-20 09:11:00 ERROR Server timeout occurred",
    "2026-12-20 09:12:00 INFO Application updated",
    "2026-12-20 09:13:00 INFO New request received",
    "2026-12-20 09:14:00 WARNING CPU usage is high",
    "2026-12-20 09:15:00 ERROR Access denied",
    "2026-12-20 09:16:00 INFO Database backup completed",
    "2026-12-20 09:17:00 INFO Server status normal",
    "2026-12-20 09:18:00 WARNING Memory almost full",
    "2026-12-20 09:19:00 ERROR Connection lost"
]

# Write logs into server.log
with open("server.log", "w") as file:
    for log in logs:
        file.write(log + "\n")

print("Sample server.log created successfully!")

# Step 2: Read log file
with open("server.log", "r") as file:
    data = file.readlines()

# Step 3: Calculate statistics
total_lines = len(data)
total_words = 0
total_characters = 0

severity_count = {
    "INFO": 0,
    "WARNING": 0,
    "ERROR": 0
}

word_counter = Counter()

for line in data:

    total_words += len(line.split())
    total_characters += len(line)

    for severity in severity_count:
        if severity in line:
            severity_count[severity] += 1

    words = re.findall(r"\b[a-zA-Z]+\b", line.lower())

    word_counter.update(words)

# Step 4: Find top 5 frequent words
top_words = word_counter.most_common(5)

# Step 5: Generate report
report = f"""
========== SERVER LOG ANALYSIS REPORT ==========

Total Lines       : {total_lines}
Total Words       : {total_words}
Total Characters  : {total_characters}

Severity Statistics:
INFO              : {severity_count['INFO']}
WARNING           : {severity_count['WARNING']}
ERROR             : {severity_count['ERROR']}

Top 5 Frequent Words:
"""

for word, count in top_words:
    report += f"{word} : {count}\n"

# Write report into report.txt
with open("report.txt", "w") as file:
    file.write(report)

print("\nReport generated successfully!")

# Step 6: Append execution timestamp
with open("audit.txt", "a") as file:
    file.write(
        "Program executed at: "
        + datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        + "\n"
    )

print("Audit log updated successfully!")

print("\n", report)