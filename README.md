# Student Grade Analyzer Using Python

## 📌 Project Overview

The **Student Grade Analyzer** is a Python-based application designed to analyze student marks and calculate their academic performance.

The application allows users to enter student details and subject marks, calculate total and average marks, determine grades, and identify pass/fail status. It also generates individual student reports and an overall class performance report.

This project demonstrates fundamental Python programming concepts through a practical real-world application.

## 🎯 Key Features

- Enter multiple student details.
- Add multiple subjects and their marks.
- Validate marks between 0 and 100.
- Calculate total marks for each student.
- Calculate average marks.
- Automatically determine grades.
- Identify student pass/fail status.
- Generate individual student performance reports.
- Generate an overall class performance report.
- Identify the highest and lowest performers.

## 🛠️ Technologies Used

- **Programming Language:** Python
- **IDE:** Visual Studio Code
- **Version Control:** Git and GitHub

## 📚 Python Concepts Used

This project demonstrates the following Python concepts:

- Variables and Data Types
- Conditional Statements (`if`, `elif`, `else`)
- Loops (`for`, `while`)
- Functions
- Lists
- Dictionaries
- Exception Handling (`try`, `except`)
- Built-in Functions (`sum()`, `max()`, `min()`, `all()`)

## 📊 Grading System

The application uses the following grade boundaries:

| Average Marks | Grade |
|---|---|
| 85 – 100 | A+ |
| 75 – 84.99 | A |
| 65 – 74.99 | B |
| 55 – 64.99 | C |
| 40 – 54.99 | S |
| Below 40 | F |

**Pass/Fail Criteria:**
- PASS: A student must obtain at least 40 marks in every subject.
- FAIL: A student fails if they obtain below 40 marks in any subject.

*Note: These are the grading rules defined for this project.*

## ⚙️ Installation and Execution

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Folder

```bash
cd student-grade-analyzer
```

### 3. Run the Python Program

```bash
python student_grade_analyzer.py
```

Alternatively, use:

```bash
python3 student_grade_analyzer.py
```

## 📂 Project Structure

```text
student-grade-analyzer/
│
├── student_grade_analyzer.py
├── README.md
│
└── screenshots/
    └── output1.png
    └── output2.png
    └── output3.png
```

## 🖥️ Sample Output

The application generates individual student performance reports containing:

- Student Name
- Student ID
- Subject Marks
- Total Marks
- Average Marks
- Grade
- Pass/Fail Status

It also generates a class performance summary containing:

- Total Number of Students
- Number of Passed Students
- Number of Failed Students
- Class Average
- Highest Performer
- Lowest Performer

## 🚀 Future Improvements

- Save student records in a database.
- Export performance reports as PDF.
- Add a graphical user interface (GUI).
- Allow users to search and update student records.
- Generate graphical performance charts.

## 👩‍💻 Author

**Wandana Gunasekara**

Computer Engineering Undergraduate

General Sir John Kotelawala Defence University

---

⭐ If you find this project interesting, feel free to explore the repository!