
# University Academic Progression Audit

student_name = input("Enter student name: ")

subjects = ["Python", "Mathematics", "English",
            "Computer Science", "Electronics"]

pass_mark = 40
attendance_requirement = 75

pending_requirements = []
marks_list = []

print("\nEnter subject marks (out of 100):")

for subject in subjects:
    marks = int(input(subject + ": "))
    marks_list.append(marks)

    if marks < pass_mark:
        pending_requirements.append(
            subject + " - Minimum 40 marks required"
        )

attendance = float(input("\nEnter attendance percentage: "))

if attendance < attendance_requirement:
    pending_requirements.append(
        "Attendance - Minimum 75% required"
    )

prerequisite = input(
    "Have you completed all prerequisites? (yes/no): "
).lower()

if prerequisite != "yes":
    pending_requirements.append(
        "Complete all prerequisite subjects"
    )

print("\n===== ACADEMIC PROGRESSION REPORT =====")
print("Student Name:", student_name)

print("\nSubject Marks:")
for i in range(len(subjects)):
    print(subjects[i], ":", marks_list[i])

print("\nAttendance:", attendance, "%")
print("Prerequisites Completed:", prerequisite)

if len(pending_requirements) == 0:
    print("\nResult: ELIGIBLE FOR NEXT SEMESTER")
    print("All academic requirements are completed.")
else:
    print("\nResult: NOT ELIGIBLE FOR NEXT SEMESTER")
    print("Outstanding Requirements:")

    for requirement in pending_requirements:
        print("-", requirement)
