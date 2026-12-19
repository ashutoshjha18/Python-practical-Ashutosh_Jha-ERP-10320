# Name: Ashutosh Jha
# Roll Number: ERP-10320
# Unit: 4
# Question: 4.2

import csv
import json
import statistics
import xml.etree.ElementTree as ET
from html import escape

records = [
    {"ID": 1, "Name": "Asha", "Branch": "Commerce", "Score": 88, "Status": "Pass"},
    {"ID": 2, "Name": "Ravi", "Branch": "Science", "Score": 76, "Status": "Pass"},
    {"ID": 3, "Name": "Neha", "Branch": "Commerce", "Score": 92, "Status": "Pass"},
    {"ID": 4, "Name": "Aman", "Branch": "Arts", "Score": 55, "Status": "Pass"},
    {"ID": 5, "Name": "Diya", "Branch": "Science", "Score": 31, "Status": "Fail"},
    {"ID": 6, "Name": "Kabir", "Branch": "Commerce", "Score": 67, "Status": "Pass"},
    {"ID": 7, "Name": "Mira", "Branch": "Arts", "Score": 81, "Status": "Pass"},
    {"ID": 8, "Name": "Dev", "Branch": "Science", "Score": 44, "Status": "Pass"},
    {"ID": 9, "Name": "Ira", "Branch": "Commerce", "Score": 29, "Status": "Fail"},
    {"ID": 10, "Name": "Arjun", "Branch": "Arts", "Score": 73, "Status": "Pass"}
]

fields = ["ID", "Name", "Branch", "Score", "Status"]
with open("students.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()
    writer.writerows(records)

with open("students.csv", "r", newline="", encoding="utf-8") as file:
    data = list(csv.DictReader(file))

for row in data:
    row["ID"] = int(row["ID"])
    row["Score"] = float(row["Score"])

threshold = float(input("Enter minimum score threshold (0-100): "))
cleaned = [row for row in data if row["Score"] >= threshold]
scores = [row["Score"] for row in data]

summary = {
    "mean_score": round(statistics.mean(scores), 2),
    "minimum_score": min(scores),
    "maximum_score": max(scores),
    "count_by_branch": {}
}
for row in data:
    branch = row["Branch"]
    summary["count_by_branch"][branch] = summary["count_by_branch"].get(branch, 0) + 1

output = {"summary": summary, "filtered_records": cleaned}
with open("students.json", "w", encoding="utf-8") as file:
    json.dump(output, file, indent=4)

root = ET.Element("Students")
for row in cleaned:
    student = ET.SubElement(root, "Student")
    for key, value in row.items():
        ET.SubElement(student, key).text = str(value)
ET.ElementTree(root).write("students.xml", encoding="utf-8", xml_declaration=True)

html_rows = "".join(
    "<tr>" + "".join(f"<td>{escape(str(value))}</td>" for value in row.values()) + "</tr>"
    for row in cleaned
)
html = """<!DOCTYPE html>
<html><head><title>Student Report</title>
<style>body{font-family:Arial;margin:30px}table{border-collapse:collapse}
th,td{border:1px solid #777;padding:8px}th{background:#dce8f5}</style>
</head><body><h1>Filtered Student Report</h1>
<table><tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>
""" + html_rows + "</table></body></html>"

with open("students.html", "w", encoding="utf-8") as file:
    file.write(html)

print("Summary:", summary)
print("Records meeting threshold:", len(cleaned))
print("Created students.csv, students.json, students.xml and students.html")
