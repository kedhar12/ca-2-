import json
def calculate_average(*marks):
    return sum(marks) / len(marks)
def get_grade(avg, pass_mark=40):
    if avg >= 80:
        return "A"
    elif avg >= 60:
        return "B"
    elif avg >= pass_mark:
        return "C"
    else:
        return "F"
students = []
for i in range(3):
    try:
        name = input("Enter Name: ")
        marks = []
        for j in range(3):
            m = float(input(f"Enter Mark {j+1}: "))
            if m < 0 or m > 100:
                raise ValueError("Marks must be between 0 and 100")
            marks.append(m)
        avg = calculate_average(*marks)
        grade = get_grade(avg)
        students.append({
            "Name": name,
            "Average": avg,
            "Grade": grade
        })
    except ValueError as e:
        print("Invalid Input:", e)
with open("report.txt", "w") as f:
    for s in students:
        f.write(f"Name: {s['Name']} | Average: {s['Average']:.2f} | Grade: {s['Grade']}\n")
with open("students.json", "w") as f:
    json.dump(students, f, indent=4)
print("\nreport.txt")
with open("report.txt", "r") as f:
    print(f.read())
print("students.json")
with open("students.json", "r") as f:
    print(f.read())
print("Report with Line Numbers")
with open("report.txt", "r") as f:
    lines = f.readlines()
for i, line in enumerate(lines, 1):
    print(f"{i}. {line.strip()}")