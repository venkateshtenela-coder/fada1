import csv
import json
import requests
# Function to calculate grade
def calculate_grade(total):
    average = total / 3
    if average >= 90:
        return "A"
    elif average >= 75:
        return "B"
    elif average >= 60:
        return "C"
    else:
        return "D"
# Create an empty list
students = []
# Read student records from CSV
with open("students.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        row = {key.strip(): value.strip()
               for key, value in row.items()}
        python = int(row["Python"])
        maths = int(row["Maths"])
        science = int(row["Science"])
        total = python + maths + science
        average = total / 3
        grade = calculate_grade(total)
        student = {
            "Roll_No": row["Roll_No"],
            "Name": row["Name"],
            "Total": total,
            "Average": round(average, 2),
            "Grade": grade
        }
        students.append(student)
# Display student results
print("Student Results:")
for student in students:
    print(student)
# Fetch supplementary data from API
url = "https://jsonplaceholder.typicode.com/users"
response = requests.get(url)
if response.status_code == 200:
    api_data = response.json()
    print("\nAPI Data Fetched Successfully!")
else:
    api_data = []
    print("Error fetching API data")
# Combine student and API data
combined_data = {
    "student_records": students,
    "supplementary_api_data": api_data
}
# Save combined data into JSON file
with open("student_results.json", "w") as file:
    json.dump(combined_data, file, indent=4)
print("\nData successfully saved to JSON file!")
