
# =====================================================
# STUDENT GRADE ANALYZER USING PYTHON
# Module 01 - Week 1
# =====================================================

# Grade boundaries
PASS_MARK = 40


# -----------------------------------------------------
# Function 1: Calculate Grade
# -----------------------------------------------------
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


# -----------------------------------------------------
# Function 2: Check Pass or Fail
# -----------------------------------------------------
def check_status(marks):

    for mark in marks:
        if mark < PASS_MARK:
            return "FAIL"

    return "PASS"


# -----------------------------------------------------
# Function 3: Analyze Student Performance
# -----------------------------------------------------
def analyze_student(student):

    marks = list(student["marks"].values())

    total = sum(marks)
    average = total / len(marks)

    grade = calculate_grade(average)
    status = check_status(marks)

    student["total"] = total
    student["average"] = average
    student["grade"] = grade
    student["status"] = status


# -----------------------------------------------------
# Function 4: Display Individual Student Report
# -----------------------------------------------------
def display_student_report(student):

    print("\n" + "=" * 50)
    print("           STUDENT PERFORMANCE REPORT")
    print("=" * 50)

    print(f"Student Name : {student['name']}")
    print(f"Student ID   : {student['id']}")

    print("\nSubject Marks")
    print("-" * 50)

    for subject, mark in student["marks"].items():
        print(f"{subject:<25} : {mark:.2f}")

    print("-" * 50)

    print(f"Total Marks  : {student['total']:.2f}")
    print(f"Average      : {student['average']:.2f}")
    print(f"Grade        : {student['grade']}")
    print(f"Status       : {student['status']}")

    print("=" * 50)


# -----------------------------------------------------
# Function 5: Display Class Performance Report
# -----------------------------------------------------
def display_class_report(students):

    print("\n" + "=" * 65)
    print("                 CLASS PERFORMANCE REPORT")
    print("=" * 65)

    total_students = len(students)

    passed = sum(
        1 for student in students
        if student["status"] == "PASS"
    )

    failed = total_students - passed

    class_average = sum(
        student["average"] for student in students
    ) / total_students

    highest_student = max(
        students, key=lambda student: student["average"]
    )

    lowest_student = min(
        students, key=lambda student: student["average"]
    )

    print(f"Total Students : {total_students}")
    print(f"Passed         : {passed}")
    print(f"Failed         : {failed}")
    print(f"Class Average  : {class_average:.2f}")

    print("\nHighest Performer")
    print(f"Name    : {highest_student['name']}")
    print(f"Average : {highest_student['average']:.2f}")

    print("\nLowest Performer")
    print(f"Name    : {lowest_student['name']}")
    print(f"Average : {lowest_student['average']:.2f}")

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


# -----------------------------------------------------
# Function 6: Get Valid Marks
# -----------------------------------------------------
def get_valid_mark(subject):

    while True:

        try:
            mark = float(
                input(f"Enter marks for {subject} (0-100): ")
            )

            if 0 <= mark <= 100:
                return mark

            print("Invalid marks! Enter a value between 0 and 100.")

        except ValueError:
            print("Invalid input! Please enter a number.")


# -----------------------------------------------------
# Main Function
# -----------------------------------------------------
def main():

    students = []

    print("\n" + "=" * 50)
    print("          STUDENT GRADE ANALYZER")
    print("=" * 50)

    # Get number of subjects
    while True:

        try:
            subject_count = int(
                input("\nEnter number of subjects: ")
            )

            if subject_count > 0:
                break

            print("Please enter at least one subject.")

        except ValueError:
            print("Please enter a valid whole number.")

    # Get subject names
    subjects = []

    print("\nEnter Subject Details")

    for i in range(subject_count):

        while True:
            subject = input(
                f"Enter subject {i + 1} name: "
            ).strip()

            if subject and subject not in subjects:
                subjects.append(subject)
                break

            print("Subject name cannot be empty or duplicated.")

    # Get number of students
    while True:

        try:
            student_count = int(
                input("\nEnter number of students: ")
            )

            if student_count > 0:
                break

            print("Please enter at least one student.")

        except ValueError:
            print("Please enter a valid whole number.")

    # Enter student details
    for i in range(student_count):

        print("\n" + "-" * 50)
        print(f"ENTER DETAILS FOR STUDENT {i + 1}")
        print("-" * 50)

        name = input("Enter student name: ").strip()
        student_id = input("Enter student ID: ").strip()

        marks = {}

        # Enter marks for each subject
        for subject in subjects:

            mark = get_valid_mark(subject)
            marks[subject] = mark

        # Create student dictionary
        student = {
            "name": name,
            "id": student_id,
            "marks": marks
        }

        # Analyze student
        analyze_student(student)

        # Store student information
        students.append(student)

        print(f"\nStudent {name} added successfully!")

    # Display individual reports
    print("\n\nINDIVIDUAL STUDENT REPORTS")

    for student in students:
        display_student_report(student)

    # Display overall class report
    display_class_report(students)

    print("\nThank you for using Student Grade Analyzer!")
    print("Program completed successfully.")


# -----------------------------------------------------
# Program Execution
# -----------------------------------------------------
if __name__ == "__main__":
    main()
