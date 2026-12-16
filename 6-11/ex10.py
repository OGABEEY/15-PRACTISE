attendance = {
    "Aziza": [1, 1, 0, 1, 1],
    "Bekzod": [1, 0, 0, 1, 0],
    "Kamola": [1, 1, 1, 1, 1]
}

perfect_students = []

for student, records in attendance.items():
    percent = round((sum(records) / len(records)) * 100)

    flag = "WARNING" if percent < 80 else ""
    print(f"{student}: {percent}% {flag}")

    if percent == 100:
        perfect_students.append(student)

print(f"Perfect attendance: {', '.join(perfect_students)}")