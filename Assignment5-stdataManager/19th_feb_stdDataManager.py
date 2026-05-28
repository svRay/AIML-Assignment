students = [
    {"name": "Aman", "marks": 85},
    {"name": "Riya", "marks": 92},
    {"name": "Kiran", "marks": 76},
    {"name": "Sneha", "marks": 88},
    {"name": "Rahul", "marks": 95}
]

# Find topper
topper = max(students, key=lambda x: x["marks"])
print("Topper:", topper["name"], "-", topper["marks"])

# Calculate class average
total_marks = sum(student["marks"] for student in students)
average = total_marks / len(students)
print("Class Average:", average)

# Assign grades
for student in students:
    marks = student["marks"]
    
    if marks >= 90:
        grade = "A"
    elif marks >= 75:
        grade = "B"
    elif marks >= 50:
        grade = "C"
    else:
        grade = "Fail"
    
    print(student["name"], "-", marks, "Grade:", grade)