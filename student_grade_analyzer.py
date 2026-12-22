
# ============================================================
# STUDENT GRADE ANALYZER USING PYTHON
# MODULE 01 - WEEK 01
# CALCULATION MODULE
# ============================================================

PASS_MARK = 40


# ------------------------------------------------------------
# 1. Calculate Grade
# ------------------------------------------------------------
def calculate_grade(average):

    if average >= 85:
        return "A+"
    elif average >= 75:
        return "A"
    elif average >= 65:
        return "B"
    elif average >= 55:
        return "C"
    elif average >= 40:
        return "S"
    else:
        return "F"


# ------------------------------------------------------------
# 2. Check Pass or Fail
# ------------------------------------------------------------
def check_status(marks):

    if not marks:
        return "NO MARKS"

    for mark in marks:
        if mark < PASS_MARK:
            return "FAIL"

    return "PASS"


# ------------------------------------------------------------
# 3. Analyze Student
# ------------------------------------------------------------
def analyze_student(student):

    marks = list(student["marks"].values())

    if not marks:
        student["total"] = 0
        student["average"] = 0
        student["grade"] = "N/A"
        student["status"] = "NO MARKS"

        return student

    total = sum(marks)
    average = total / len(marks)

    student["total"] = total
    student["average"] = average
    student["grade"] = calculate_grade(average)
    student["status"] = check_status(marks)

    return student


# ------------------------------------------------------------
# 4. Individual Student Report
# ------------------------------------------------------------
def display_student_report(student):

    analyze_student(student)

    print("\n" + "=" * 55)
    print("          STUDENT PERFORMANCE REPORT")
    print("=" * 55)

    print(f"Student Name : {student['name']}")
    print(f"Student ID   : {student['id']}")

    print("\nSubject Marks")
    print("-" * 55)

    for subject, mark in student["marks"].items():
        print(f"{subject:<35} : {mark:.2f}")

    print("-" * 55)

    print(f"Total Marks  : {student['total']:.2f}")
    print(f"Average      : {student['average']:.2f}")
    print(f"Grade        : {student['grade']}")
    print(f"Status       : {student['status']}")

    print("=" * 55)


# ------------------------------------------------------------
# 5. Class Performance Report
# ------------------------------------------------------------
def display_class_report(students):

    print("\n" + "=" * 65)
    print("                 CLASS PERFORMANCE REPORT")
    print("=" * 65)

    if not students:
        print("No student records available.")
        return

    for student in students:
        analyze_student(student)

    total_students = len(students)

    passed = sum(
        1 for s in students
        if s["status"] == "PASS"
    )

    failed = sum(
        1 for s in students
        if s["status"] == "FAIL"
    )

    class_average = sum(
        s["average"] for s in students
    ) / total_students

    highest = max(
        students,
        key=lambda s: s["average"]
    )

    lowest = min(
        students,
        key=lambda s: s["average"]
    )

    print(f"Total Students : {total_students}")
    print(f"Passed         : {passed}")
    print(f"Failed         : {failed}")
    print(f"Class Average  : {class_average:.2f}%")

    print("\nHighest Performer")
    print(f"Name    : {highest['name']}")
    print(f"Average : {highest['average']:.2f}%")

    print("\nLowest Performer")
    print(f"Name    : {lowest['name']}")
    print(f"Average : {lowest['average']:.2f}%")

    print("\nStudent Summary")
    print("-" * 65)

    print(
        f"{'Student Name':<20}"
        f"{'Average':<12}"
        f"{'Grade':<10}"
        f"{'Status'}"
    )

    print("-" * 65)

    for student in students:

        print(
            f"{student['name']:<20}"
            f"{student['average']:<12.2f}"
            f"{student['grade']:<10}"
            f"{student['status']}"
        )

    print("=" * 65)


# ------------------------------------------------------------
# 6. Get Valid Mark
# ------------------------------------------------------------
def get_valid_mark(subject):

    while True:

        try:

            mark = float(
                input(f"Enter marks for {subject} (0-100): ")
            )

            if 0 <= mark <= 100:
                return mark

            print("Enter marks between 0 and 100.")

        except ValueError:
            print("Please enter a valid number.")


# ------------------------------------------------------------
# 7. Main Function - CLI Version
# ------------------------------------------------------------
def main():

    students = []

    print("\n" + "=" * 55)
    print("             STUDENT GRADE ANALYZER")
    print("=" * 55)

    while True:

        try:
            student_count = int(
                input("\nEnter number of students: ")
            )

            if student_count > 0:
                break

            print("Enter at least one student.")

        except ValueError:
            print("Enter a valid whole number.")

    for i in range(student_count):

        print("\n" + "-" * 55)
        print(f"STUDENT {i + 1}")
        print("-" * 55)

        name = input("Student name: ").strip()
        student_id = input("Student ID: ").strip()

        marks = {}

        while True:

            subject = input(
                "Enter subject name (or DONE to finish): "
            ).strip()

            if subject.upper() == "DONE":
                break

            if not subject:
                print("Subject cannot be empty.")
                continue

            if any(s.lower() == subject.lower() for s in marks):
                print("Subject already exists.")
                continue

            marks[subject] = get_valid_mark(subject)

        student = {
            "name": name,
            "id": student_id,
            "marks": marks
        }

        analyze_student(student)
        students.append(student)

        print(f"{name} added successfully!")

    print("\nINDIVIDUAL STUDENT REPORTS")

    for student in students:
        display_student_report(student)

    display_class_report(students)

    print("\nThank you for using Student Grade Analyzer!")


# ------------------------------------------------------------
# PROGRAM EXECUTION
# ------------------------------------------------------------
if __name__ == "__main__":
    main()
