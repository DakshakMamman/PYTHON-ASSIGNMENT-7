"""
Attendance Register

Task:
- Track attendance of students.
- Use a dictionary { "student_id": {"name": str, "present_days": list, "absent_days": list} }
- Functions to mark attendance, check history, and get reports.
- Use your head/logic to mark multiple students at once.
- Use **kwargs for flexible reporting (e.g., only_present=True).

// NOT FOR THIS ASSIGNMENT
Future OOP Extension:
- Student class with mark_present() and mark_absent().
- AttendanceRegister class that manages records.
"""

import datetime

attendance = {}

def register_student(student_id, name):
    if student_id not in attendance:
        attendance[student_id] = {
            "name": name,
            "present_days": [],
            "absent_days": []
        }
    else:
        print(f"Student {student_id} is already registered.")


def mark_present(student_ids):
    today = str(datetime.date.today())
    for sid in student_ids:
        if sid in attendance:
            if today not in attendance[sid]["present_days"]:
                attendance[sid]["present_days"].append(today)
            # Optional: Remove from absent if mistakenly marked
            if today in attendance[sid]["absent_days"]:
                attendance[sid]["absent_days"].remove(today)
        else:
            print(f"Student {sid} is not registered.")


def mark_absent(student_ids):
    today = str(datetime.date.today())
    for sid in student_ids:
        if sid in attendance:
            if today not in attendance[sid]["absent_days"]:
                attendance[sid]["absent_days"].append(today)
            if today in attendance[sid]["present_days"]:
                attendance[sid]["present_days"].remove(today)
        else:
            print(f"Student {sid} is not registered.")


def get_attendance(student_id):
    if student_id in attendance:
        return attendance[student_id]
    else:
        return f"Student {student_id} not found."

def get_report(**kwargs):
    report = {}
    for sid, info in attendance.items():
        if kwargs.get("only_present") and not info["present_days"]:
            continue
        if kwargs.get("only_absent") and not info["absent_days"]:
            continue
        if "date" in kwargs:
            date = kwargs["date"]
            if date not in info["present_days"] and date not in info["absent_days"]:
                continue
        report[sid] = {
            "name": info["name"],
            "present": len(info["present_days"]),
            "absent": len(info["absent_days"])
        }
    return report
register_student("S001", "Alice")
register_student("S002", "Bob")

mark_present(["S001"])
mark_absent(["S002"])

print(get_attendance("S001"))
print(get_attendance("S002"))

print(get_report())
print(get_report(only_present=True))
