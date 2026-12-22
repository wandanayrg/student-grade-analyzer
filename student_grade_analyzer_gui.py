
# ============================================================
# STUDENT GRADE ANALYZER USING PYTHON
# MODULE 01 - WEEK 01
# RESPONSIVE GUI VERSION
# ============================================================

import tkinter as tk
from tkinter import ttk, messagebox, simpledialog

from student_grade_analyzer import analyze_student


# ============================================================
# 1. COLOUR THEME
# ============================================================

BG = "#F4F6FC"
WHITE = "#FFFFFF"
SIDEBAR = "#202442"

PRIMARY = "#6558D9"
PRIMARY_DARK = "#5144C5"
BLUE = "#3985D6"
GREEN = "#159B70"
RED = "#DC5265"
GREY = "#9298AA"

TEXT = "#20243A"
MUTED = "#535D73"
BORDER = "#DCE1EB"
INPUT_BG = "#F0F2F8"


# ============================================================
# 2. APPLICATION DATA
# ============================================================

students = []
subject_inputs = []
editing_student = None


# ============================================================
# 3. MAIN WINDOW
# ============================================================

root = tk.Tk()
root.title("Student Grade Analyzer")
root.geometry("1450x850")
root.minsize(950, 650)
root.configure(bg=BG)


# ============================================================
# 4. TKINTER STYLE
# ============================================================

style = ttk.Style()
style.theme_use("clam")

style.configure(
    "Treeview",
    background=WHITE,
    foreground=TEXT,
    rowheight=38,
    fieldbackground=WHITE,
    font=("Segoe UI", 10),
    borderwidth=0
)

style.configure(
    "Treeview.Heading",
    background="#ECEEF5",
    foreground=TEXT,
    font=("Segoe UI", 9, "bold"),
    padding=11,
    relief="flat"
)

style.map(
    "Treeview",
    background=[("selected", "#E5E1FF")],
    foreground=[("selected", TEXT)]
)

style.configure(
    "Vertical.TScrollbar",
    background="#D7D9E6",
    troughcolor=BG,
    borderwidth=0
)


# ============================================================
# 5. HELPER FUNCTIONS
# ============================================================

def make_card(parent):
    return tk.Frame(
        parent,
        bg=WHITE,
        highlightbackground=BORDER,
        highlightthickness=1
    )


def make_button(parent, text, command, color=PRIMARY):
    return tk.Button(
        parent,
        text=text,
        command=command,
        bg=color,
        fg=WHITE,
        activebackground=PRIMARY_DARK,
        activeforeground=WHITE,
        font=("Segoe UI", 10, "bold"),
        relief="flat",
        bd=0,
        cursor="hand2",
        padx=12,
        pady=10
    )


def make_entry(parent, variable=None):
    return tk.Entry(
        parent,
        textvariable=variable,
        font=("Segoe UI", 10),
        bg=INPUT_BG,
        fg=TEXT,
        insertbackground=TEXT,
        relief="flat",
        bd=0
    )


def find_student(student_id):
    for student in students:
        if student["id"] == student_id:
            return student
    return None


def refresh_student(student):
    analyze_student(student)


# ============================================================
# 6. MAIN LAYOUT
# ============================================================

main_frame = tk.Frame(root, bg=BG)
main_frame.pack(fill="both", expand=True)


# ============================================================
# 7. SIDEBAR
# ============================================================

sidebar = tk.Frame(
    main_frame,
    bg=SIDEBAR,
    width=250
)

sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

tk.Label(
    sidebar,
    text="✦  Grade Analyzer",
    bg=SIDEBAR,
    fg="#FFFFFF",
    font=("Segoe UI", 16, "bold"),
    anchor="w"
).pack(anchor="w", padx=18, pady=(35, 5))

tk.Label(
    sidebar,
    text="STUDENT MANAGEMENT",
    bg=SIDEBAR,
    fg="#C5C9DA",
    font=("Segoe UI", 9, "bold")
).pack(anchor="w", padx=20, pady=(5, 35))


# Sidebar navigation

def sidebar_button(text, command):
    button = tk.Button(
        sidebar,
        text=text,
        command=command,
        bg=SIDEBAR,
        fg="#E5E7F0",
        activebackground="#343A60",
        activeforeground=WHITE,
        font=("Segoe UI", 10),
        anchor="w",
        relief="flat",
        bd=0,
        cursor="hand2",
        padx=20,
        pady=13
    )
    button.pack(fill="x", padx=8, pady=3)


# ============================================================
# 8. CONTENT AREA
# ============================================================

content = tk.Frame(main_frame, bg=BG)
content.pack(side="left", fill="both", expand=True)


# ============================================================
# 9. HEADER
# ============================================================

header = tk.Frame(content, bg=BG)
header.pack(fill="x", padx=22, pady=(20, 10))

tk.Label(
    header,
    text="Dashboard",
    bg=BG,
    fg=TEXT,
    font=("Segoe UI", 24, "bold")
).pack(anchor="w")

tk.Label(
    header,
    text="Manage and monitor student academic performance.",
    bg=BG,
    fg=MUTED,
    font=("Segoe UI", 10)
).pack(anchor="w", pady=4)


# ============================================================
# 10. DASHBOARD CARDS
# ============================================================

dashboard = tk.Frame(content, bg=BG)
dashboard.pack(fill="x", padx=18, pady=10)

dashboard_values = {}


def create_dashboard_card(title, key, color):
    card = make_card(dashboard)
    card.pack(side="left", fill="both", expand=True, padx=5)

    tk.Label(
        card,
        text=title,
        bg=WHITE,
        fg=MUTED,
        font=("Segoe UI", 9, "bold")
    ).pack(anchor="w", padx=13, pady=(12, 4))

    value = tk.Label(
        card,
        text="0",
        bg=WHITE,
        fg=color,
        font=("Segoe UI", 22, "bold")
    )
    value.pack(anchor="w", padx=13, pady=(0, 12))

    dashboard_values[key] = value


create_dashboard_card("Total Students", "total", PRIMARY)
create_dashboard_card("Passed Students", "passed", GREEN)
create_dashboard_card("Failed Students", "failed", RED)
create_dashboard_card("Class Average", "average", BLUE)


# ============================================================
# 11. WORK AREA
# ============================================================

work_area = tk.Frame(content, bg=BG)
work_area.pack(fill="both", expand=True, padx=18, pady=10)

work_area.grid_columnconfigure(0, weight=1, minsize=270)
work_area.grid_columnconfigure(1, weight=2, minsize=350)
work_area.grid_rowconfigure(0, weight=1)


# ============================================================
# 12. STUDENT FORM PANEL
# ============================================================

form_card = make_card(work_area)

form_card.grid(
    row=0,
    column=0,
    sticky="nsew",
    padx=(0, 8)
)

form_canvas = tk.Canvas(
    form_card,
    bg=WHITE,
    highlightthickness=0
)

form_scrollbar = ttk.Scrollbar(
    form_card,
    orient="vertical",
    command=form_canvas.yview
)

form_inner = tk.Frame(form_canvas, bg=WHITE)

form_window = form_canvas.create_window(
    (0, 0),
    window=form_inner,
    anchor="nw"
)

form_canvas.configure(
    yscrollcommand=form_scrollbar.set
)

form_canvas.pack(side="left", fill="both", expand=True)
form_scrollbar.pack(side="right", fill="y")


def update_form_scroll(event=None):
    form_canvas.configure(
        scrollregion=form_canvas.bbox("all")
    )
    form_canvas.itemconfigure(
        form_window,
        width=form_canvas.winfo_width()
    )


form_inner.bind("<Configure>", update_form_scroll)
form_canvas.bind("<Configure>", update_form_scroll)


# ============================================================
# 13. FORM HEADER
# ============================================================

form_heading = tk.Label(
    form_inner,
    text="Add New Student",
    bg=WHITE,
    fg=TEXT,
    font=("Segoe UI", 16, "bold")
)

form_heading.pack(anchor="w", padx=17, pady=(17, 3))

tk.Label(
    form_inner,
    text="Enter student information and subject marks.",
    bg=WHITE,
    fg=MUTED,
    font=("Segoe UI", 9)
).pack(anchor="w", padx=17, pady=(0, 17))


# ============================================================
# 14. STUDENT DETAILS
# ============================================================

name_var = tk.StringVar()
id_var = tk.StringVar()

tk.Label(
    form_inner,
    text="STUDENT NAME",
    bg=WHITE,
    fg=TEXT,
    font=("Segoe UI", 9, "bold")
).pack(anchor="w", padx=17, pady=(5, 5))

name_entry = make_entry(form_inner, name_var)
name_entry.pack(fill="x", padx=17, ipady=10)

tk.Label(
    form_inner,
    text="STUDENT ID",
    bg=WHITE,
    fg=TEXT,
    font=("Segoe UI", 9, "bold")
).pack(anchor="w", padx=17, pady=(15, 5))

id_entry = make_entry(form_inner, id_var)
id_entry.pack(fill="x", padx=17, ipady=10)


# ============================================================
# 15. SUBJECT INPUTS
# ============================================================

tk.Label(
    form_inner,
    text="SUBJECTS AND MARKS",
    bg=WHITE,
    fg=TEXT,
    font=("Segoe UI", 10, "bold")
).pack(anchor="w", padx=17, pady=(20, 5))

tk.Label(
    form_inner,
    text="Add different subjects for each student.",
    bg=WHITE,
    fg=MUTED,
    font=("Segoe UI", 9)
).pack(anchor="w", padx=17, pady=(0, 10))

subjects_frame = tk.Frame(form_inner, bg=WHITE)
subjects_frame.pack(fill="x", padx=17)


def add_subject_input(subject="", mark=""):
    row = tk.Frame(
        subjects_frame,
        bg=INPUT_BG,
        padx=4,
        pady=5
    )
    row.pack(fill="x", pady=4)

    subject_var = tk.StringVar(value=subject)
    mark_var = tk.StringVar(
        value=str(mark) if mark != "" else ""
    )

    subject_entry = tk.Entry(
        row,
        textvariable=subject_var,
        font=("Segoe UI", 10),
        bg=WHITE,
        fg=TEXT,
        relief="flat"
    )
    subject_entry.pack(
        side="left",
        fill="x",
        expand=True,
        ipady=9,
        padx=3
    )

    mark_entry = tk.Entry(
        row,
        textvariable=mark_var,
        font=("Segoe UI", 10),
        width=8,
        bg=WHITE,
        fg=TEXT,
        relief="flat"
    )
    mark_entry.pack(side="left", ipady=9, padx=3)

    def remove_row():
        row.destroy()

        if (subject_var, mark_var) in subject_inputs:
            subject_inputs.remove((subject_var, mark_var))

        update_form_scroll()

    tk.Button(
        row,
        text="×",
        command=remove_row,
        bg="#FFE9EC",
        fg=RED,
        relief="flat",
        font=("Segoe UI", 13, "bold"),
        cursor="hand2"
    ).pack(side="right", padx=3)

    subject_inputs.append((subject_var, mark_var))
    update_form_scroll()


def add_subject_row():
    add_subject_input()


make_button(
    form_inner,
    "+ Add Subject",
    add_subject_row,
    PRIMARY
).pack(fill="x", padx=17, pady=10)


# ============================================================
# 16. COLLECT AND VALIDATE SUBJECT MARKS
# ============================================================

def collect_subject_marks():
    marks = {}

    for subject_var, mark_var in subject_inputs:
        subject = subject_var.get().strip()
        mark_text = mark_var.get().strip()

        if not subject and not mark_text:
            continue

        if not subject or not mark_text:
            raise ValueError(
                "Enter both subject name and marks."
            )

        try:
            mark = float(mark_text)
        except ValueError:
            raise ValueError(
                f"Invalid marks for {subject}."
            )

        if not 0 <= mark <= 100:
            raise ValueError(
                f"{subject}: marks must be between 0 and 100."
            )

        if any(s.lower() == subject.lower() for s in marks):
            raise ValueError(
                f"Duplicate subject: {subject}"
            )

        marks[subject] = mark

    return marks


# ============================================================
# 17. CLEAR FORM
# ============================================================

def clear_form():
    global editing_student

    editing_student = None

    name_var.set("")
    id_var.set("")

    for widget in subjects_frame.winfo_children():
        widget.destroy()

    subject_inputs.clear()
    add_subject_input()

    form_heading.config(text="Add New Student")

    save_button.config(
        text="Add Student",
        bg=PRIMARY,
        command=add_student
    )

    update_form_scroll()


# ============================================================
# 18. ADD STUDENT
# ============================================================

def add_student():
    name = name_var.get().strip()
    student_id = id_var.get().strip()

    if not name or not student_id:
        messagebox.showwarning(
            "Missing Information",
            "Enter student name and ID."
        )
        return

    if find_student(student_id):
        messagebox.showerror(
            "Duplicate ID",
            "This student ID already exists."
        )
        return

    try:
        marks = collect_subject_marks()
    except ValueError as error:
        messagebox.showerror(
            "Invalid Information",
            str(error)
        )
        return

    if not marks:
        messagebox.showwarning(
            "No Subjects",
            "Please add at least one subject."
        )
        return

    student = {
        "name": name,
        "id": student_id,
        "marks": marks
    }

    analyze_student(student)
    students.append(student)

    update_table()
    update_dashboard()
    clear_form()

    messagebox.showinfo(
        "Success",
        f"{name} added successfully!"
    )


# ============================================================
# 19. FORM BUTTONS
# ============================================================

save_button = make_button(
    form_inner,
    "Add Student",
    add_student,
    PRIMARY
)

save_button.pack(fill="x", padx=17, pady=(10, 5))

make_button(
    form_inner,
    "Clear Form",
    clear_form,
    GREY
).pack(fill="x", padx=17, pady=(0, 20))

add_subject_input()


# ============================================================
# 20. STUDENT RECORDS PANEL
# ============================================================

records_card = make_card(work_area)

records_card.grid(
    row=0,
    column=1,
    sticky="nsew",
    padx=(8, 0)
)


# ============================================================
# 21. RECORDS HEADER
# ============================================================

records_header = tk.Frame(records_card, bg=WHITE)
records_header.pack(fill="x", padx=15, pady=(15, 5))

tk.Label(
    records_header,
    text="Student Records",
    bg=WHITE,
    fg=TEXT,
    font=("Segoe UI", 17, "bold")
).pack(anchor="w")

tk.Label(
    records_header,
    text="Search and manage registered students.",
    bg=WHITE,
    fg=MUTED,
    font=("Segoe UI", 9)
).pack(anchor="w", pady=3)


# ============================================================
# 22. SEARCH
# ============================================================

search_var = tk.StringVar()

search_entry = make_entry(records_card, search_var)
search_entry.pack(
    fill="x",
    padx=15,
    pady=(10, 5),
    ipady=10
)


# ============================================================
# 23. ACTION BUTTON CONTAINER
# ============================================================

actions = tk.Frame(records_card, bg=WHITE)
actions.pack(fill="x", padx=12, pady=(8, 12))

actions.grid_columnconfigure(0, weight=1)
actions.grid_columnconfigure(1, weight=1)


# ============================================================
# 24. STUDENT TABLE
# ============================================================

table_frame = tk.Frame(records_card, bg=WHITE)
table_frame.pack(
    fill="both",
    expand=True,
    padx=12,
    pady=5
)

columns = (
    "id",
    "name",
    "total",
    "average",
    "grade",
    "status"
)

student_table = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings",
    selectmode="browse"
)

headings = {
    "id": "STUDENT ID",
    "name": "STUDENT NAME",
    "total": "TOTAL",
    "average": "AVERAGE",
    "grade": "GRADE",
    "status": "STATUS"
}

for column, heading in headings.items():
    student_table.heading(column, text=heading)
    student_table.column(
        column,
        width=100,
        anchor="center"
    )

student_table.column("name", width=135)

vertical_scroll = ttk.Scrollbar(
    table_frame,
    orient="vertical",
    command=student_table.yview
)

horizontal_scroll = ttk.Scrollbar(
    table_frame,
    orient="horizontal",
    command=student_table.xview
)

student_table.configure(
    yscrollcommand=vertical_scroll.set,
    xscrollcommand=horizontal_scroll.set
)

student_table.grid(row=0, column=0, sticky="nsew")
vertical_scroll.grid(row=0, column=1, sticky="ns")
horizontal_scroll.grid(row=1, column=0, sticky="ew")

table_frame.grid_rowconfigure(0, weight=1)
table_frame.grid_columnconfigure(0, weight=1)


# ============================================================
# 25. GET SELECTED STUDENT
# ============================================================

def get_selected_student():
    selection = student_table.selection()

    if not selection:
        messagebox.showwarning(
            "No Selection",
            "Please select a student from the table first."
        )
        return None

    student_id = student_table.item(
        selection[0],
        "values"
    )[0]

    return find_student(student_id)


# ============================================================
# 26. UPDATE TABLE
# ============================================================

def update_table():
    for item in student_table.get_children():
        student_table.delete(item)

    keyword = search_var.get().strip().lower()

    for student in students:
        analyze_student(student)

        if (
            keyword
            and keyword not in student["name"].lower()
            and keyword not in student["id"].lower()
        ):
            continue

        student_table.insert(
            "",
            "end",
            values=(
                student["id"],
                student["name"],
                f"{student['total']:.2f}",
                f"{student['average']:.2f}%",
                student["grade"],
                student["status"]
            )
        )


search_var.trace_add(
    "write",
    lambda *args: update_table()
)


# ============================================================
# 27. UPDATE DASHBOARD
# ============================================================

def update_dashboard():
    total = len(students)
    passed = 0
    failed = 0

    for student in students:
        analyze_student(student)

        if student["status"] == "PASS":
            passed += 1
        else:
            failed += 1

    average = (
        sum(s["average"] for s in students) / total
        if total else 0
    )

    dashboard_values["total"].config(text=str(total))
    dashboard_values["passed"].config(text=str(passed))
    dashboard_values["failed"].config(text=str(failed))
    dashboard_values["average"].config(
        text=f"{average:.2f}%"
    )


# ============================================================
# 28. VIEW STUDENT
# ============================================================

def view_report():
    student = get_selected_student()

    if not student:
        return

    analyze_student(student)

    window = tk.Toplevel(root)
    window.title("Student Performance Report")
    window.geometry("600x650")
    window.minsize(400, 450)
    window.configure(bg=BG)

    card = make_card(window)
    card.pack(fill="both", expand=True, padx=20, pady=20)

    tk.Label(
        card,
        text="Student Performance Report",
        bg=WHITE,
        fg=TEXT,
        font=("Segoe UI", 18, "bold")
    ).pack(anchor="w", padx=20, pady=(20, 5))

    tk.Label(
        card,
        text=f"Name: {student['name']}\nStudent ID: {student['id']}",
        bg=WHITE,
        fg=MUTED,
        font=("Segoe UI", 11),
        justify="left"
    ).pack(anchor="w", padx=20, pady=10)

    tk.Label(
        card,
        text="SUBJECT RESULTS",
        bg=WHITE,
        fg=TEXT,
        font=("Segoe UI", 10, "bold")
    ).pack(anchor="w", padx=20, pady=10)

    report_table = ttk.Treeview(
        card,
        columns=("subject", "mark"),
        show="headings",
        height=10
    )

    report_table.heading("subject", text="SUBJECT")
    report_table.heading("mark", text="MARKS")

    report_table.column("subject", width=300)
    report_table.column("mark", width=120, anchor="center")

    report_table.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=5
    )

    for subject, mark in student["marks"].items():
        report_table.insert(
            "",
            "end",
            values=(subject, f"{mark:.2f}")
        )

    summary = (
        f"Total: {student['total']:.2f}\n"
        f"Average: {student['average']:.2f}%\n"
        f"Grade: {student['grade']}\n"
        f"Status: {student['status']}"
    )

    tk.Label(
        card,
        text=summary,
        bg=WHITE,
        fg=PRIMARY,
        font=("Segoe UI", 11, "bold"),
        justify="left"
    ).pack(anchor="w", padx=20, pady=15)


# ============================================================
# 29. EDIT STUDENT
# ============================================================

def edit_student():
    global editing_student

    student = get_selected_student()

    if not student:
        return

    editing_student = student

    name_var.set(student["name"])
    id_var.set(student["id"])

    for widget in subjects_frame.winfo_children():
        widget.destroy()

    subject_inputs.clear()

    for subject, mark in student["marks"].items():
        add_subject_input(subject, mark)

    if not student["marks"]:
        add_subject_input()

    form_heading.config(text="Edit Student")

    def save_edit():
        new_name = name_var.get().strip()
        new_id = id_var.get().strip()

        if not new_name or not new_id:
            messagebox.showwarning(
                "Validation",
                "Name and ID are required."
            )
            return

        existing = find_student(new_id)

        if existing and existing is not student:
            messagebox.showerror(
                "Duplicate ID",
                "This ID belongs to another student."
            )
            return

        try:
            new_marks = collect_subject_marks()
        except ValueError as error:
            messagebox.showerror(
                "Invalid Information",
                str(error)
            )
            return

        if not new_marks:
            messagebox.showwarning(
                "No Subjects",
                "Please add at least one subject."
            )
            return

        student["name"] = new_name
        student["id"] = new_id
        student["marks"] = new_marks

        analyze_student(student)

        update_table()
        update_dashboard()
        clear_form()

        messagebox.showinfo(
            "Updated",
            "Student information updated successfully."
        )

    save_button.config(
        text="Save Changes",
        bg=GREEN,
        command=save_edit
    )

    form_canvas.yview_moveto(0)


# ============================================================
# 30. DELETE STUDENT
# ============================================================

def delete_student():
    student = get_selected_student()

    if not student:
        return

    confirm = messagebox.askyesno(
        "Delete Student",
        f"Are you sure you want to delete "
        f"{student['name']} ({student['id']})?"
    )

    if confirm:
        students.remove(student)

        if editing_student is student:
            clear_form()

        update_table()
        update_dashboard()

        messagebox.showinfo(
            "Deleted",
            "Student deleted successfully."
        )


# ============================================================
# 31. MANAGE STUDENT SUBJECTS
# ============================================================

def manage_student_subjects():
    student = get_selected_student()

    if not student:
        return

    window = tk.Toplevel(root)
    window.title("Manage Student Subjects")
    window.geometry("750x650")
    window.minsize(480, 450)
    window.configure(bg=BG)

    card = make_card(window)
    card.pack(fill="both", expand=True, padx=20, pady=20)

    tk.Label(
        card,
        text="Manage Subjects",
        bg=WHITE,
        fg=TEXT,
        font=("Segoe UI", 18, "bold")
    ).pack(anchor="w", padx=20, pady=(20, 5))

    tk.Label(
        card,
        text=f"Student: {student['name']} | ID: {student['id']}",
        bg=WHITE,
        fg=MUTED,
        font=("Segoe UI", 10)
    ).pack(anchor="w", padx=20, pady=(0, 15))

    subject_table = ttk.Treeview(
        card,
        columns=("subject", "mark"),
        show="headings",
        height=9
    )

    subject_table.heading("subject", text="SUBJECT NAME")
    subject_table.heading("mark", text="MARKS")

    subject_table.column("subject", width=350)
    subject_table.column("mark", width=120, anchor="center")

    subject_table.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=10
    )

    def refresh():
        for item in subject_table.get_children():
            subject_table.delete(item)

        for subject, mark in student["marks"].items():
            subject_table.insert(
                "",
                "end",
                iid=subject,
                values=(subject, f"{mark:.2f}")
            )

        analyze_student(student)
        update_table()
        update_dashboard()

    refresh()

    # ADD SUBJECT

    tk.Label(
        card,
        text="ADD NEW SUBJECT",
        bg=WHITE,
        fg=TEXT,
        font=("Segoe UI", 10, "bold")
    ).pack(anchor="w", padx=20, pady=(15, 5))

    add_frame = tk.Frame(card, bg=WHITE)
    add_frame.pack(fill="x", padx=20, pady=5)

    subject_var = tk.StringVar()
    mark_var = tk.StringVar()

    make_entry(
        add_frame,
        subject_var
    ).pack(
        side="left",
        fill="x",
        expand=True,
        padx=(0, 8),
        ipady=9
    )

    make_entry(
        add_frame,
        mark_var
    ).pack(
        side="left",
        padx=5,
        ipady=9
    )

    def add_existing_subject():
        subject = subject_var.get().strip()

        if not subject:
            messagebox.showwarning(
                "Required",
                "Enter a subject name.",
                parent=window
            )
            return

        if any(
            s.lower() == subject.lower()
            for s in student["marks"]
        ):
            messagebox.showwarning(
                "Duplicate",
                "This subject already exists.",
                parent=window
            )
            return

        try:
            mark = float(mark_var.get())

            if not 0 <= mark <= 100:
                raise ValueError

        except ValueError:
            messagebox.showerror(
                "Invalid Marks",
                "Enter a number between 0 and 100.",
                parent=window
            )
            return

        student["marks"][subject] = mark

        refresh()
        subject_var.set("")
        mark_var.set("")

        messagebox.showinfo(
            "Success",
            f"{subject} added successfully.",
            parent=window
        )

    make_button(
        add_frame,
        "+ Add",
        add_existing_subject,
        GREEN
    ).pack(side="left", padx=5)

    # EDIT SUBJECT MARK

    def edit_subject_mark():
        selection = subject_table.selection()

        if not selection:
            messagebox.showwarning(
                "Selection",
                "Select a subject first.",
                parent=window
            )
            return

        subject = subject_table.item(
            selection[0],
            "values"
        )[0]

        new_mark = simpledialog.askfloat(
            "Edit Marks",
            f"Enter new marks for {subject}:",
            initialvalue=student["marks"][subject],
            minvalue=0,
            maxvalue=100,
            parent=window
        )

        if new_mark is None:
            return

        student["marks"][subject] = new_mark
        refresh()

    # REMOVE SUBJECT

    def remove_subject():
        selection = subject_table.selection()

        if not selection:
            messagebox.showwarning(
                "Selection",
                "Select a subject first.",
                parent=window
            )
            return

        subject = subject_table.item(
            selection[0],
            "values"
        )[0]

        confirm = messagebox.askyesno(
            "Remove Subject",
            f"Remove {subject} from {student['name']}?",
            parent=window
        )

        if confirm:
            del student["marks"][subject]
            refresh()

            messagebox.showinfo(
                "Removed",
                "Subject removed successfully.",
                parent=window
            )

    # SUBJECT BUTTONS

    button_frame = tk.Frame(card, bg=WHITE)
    button_frame.pack(fill="x", padx=20, pady=15)

    make_button(
        button_frame,
        "Edit Mark",
        edit_subject_mark,
        BLUE
    ).pack(side="left", padx=3)

    make_button(
        button_frame,
        "Remove Subject",
        remove_subject,
        RED
    ).pack(side="left", padx=3)

    make_button(
        button_frame,
        "Close",
        window.destroy,
        GREY
    ).pack(side="right")


# ============================================================
# 32. CLASS PERFORMANCE REPORT
# ============================================================

def show_class_report():
    if not students:
        messagebox.showinfo(
            "Class Report",
            "No student records available."
        )
        return

    window = tk.Toplevel(root)
    window.title("Class Performance Report")
    window.geometry("850x650")
    window.minsize(500, 450)
    window.configure(bg=BG)

    card = make_card(window)
    card.pack(fill="both", expand=True, padx=20, pady=20)

    tk.Label(
        card,
        text="Class Performance Report",
        bg=WHITE,
        fg=TEXT,
        font=("Segoe UI", 20, "bold")
    ).pack(anchor="w", padx=20, pady=20)

    for student in students:
        analyze_student(student)

    total = len(students)

    passed = sum(
        s["status"] == "PASS" for s in students
    )

    failed = total - passed

    average = sum(
        s["average"] for s in students
    ) / total

    highest = max(
        students,
        key=lambda s: s["average"]
    )

    lowest = min(
        students,
        key=lambda s: s["average"]
    )

    summary = (
        f"Total Students: {total}\n"
        f"Passed Students: {passed}\n"
        f"Failed Students: {failed}\n"
        f"Class Average: {average:.2f}%\n\n"
        f"Highest Performer: {highest['name']} "
        f"({highest['average']:.2f}%)\n"
        f"Lowest Performer: {lowest['name']} "
        f"({lowest['average']:.2f}%)"
    )

    tk.Label(
        card,
        text=summary,
        bg=WHITE,
        fg=PRIMARY,
        font=("Segoe UI", 11, "bold"),
        justify="left"
    ).pack(anchor="w", padx=20, pady=10)

    report = ttk.Treeview(
        card,
        columns=("id", "name", "average", "grade", "status"),
        show="headings"
    )

    for col, heading in [
        ("id", "STUDENT ID"),
        ("name", "NAME"),
        ("average", "AVERAGE"),
        ("grade", "GRADE"),
        ("status", "STATUS")
    ]:
        report.heading(col, text=heading)
        report.column(
            col,
            width=130,
            anchor="center"
        )

    report.pack(fill="both", expand=True, padx=20, pady=15)

    for student in students:
        report.insert(
            "",
            "end",
            values=(
                student["id"],
                student["name"],
                f"{student['average']:.2f}%",
                student["grade"],
                student["status"]
            )
        )


# ============================================================
# 33. LARGE STUDENT ACTION BUTTONS
# ============================================================

def create_action_button(parent, text, command, color):
    return tk.Button(
        parent,
        text=text,
        command=command,
        bg=color,
        fg=WHITE,
        activebackground=PRIMARY_DARK,
        activeforeground=WHITE,
        font=("Segoe UI", 10, "bold"),
        relief="flat",
        bd=0,
        cursor="hand2",
        height=2,
        padx=10,
        pady=8
    )


create_action_button(
    actions,
    "VIEW STUDENT",
    view_report,
    BLUE
).grid(
    row=0,
    column=0,
    sticky="ew",
    padx=5,
    pady=5
)

create_action_button(
    actions,
    "EDIT STUDENT",
    edit_student,
    PRIMARY
).grid(
    row=0,
    column=1,
    sticky="ew",
    padx=5,
    pady=5
)

create_action_button(
    actions,
    "MANAGE SUBJECTS",
    manage_student_subjects,
    GREEN
).grid(
    row=1,
    column=0,
    sticky="ew",
    padx=5,
    pady=5
)

create_action_button(
    actions,
    "DELETE STUDENT",
    delete_student,
    RED
).grid(
    row=1,
    column=1,
    sticky="ew",
    padx=5,
    pady=5
)


# ============================================================
# 34. CLASS REPORT BUTTON
# ============================================================

make_button(
    records_card,
    "View Class Performance Report",
    show_class_report,
    SIDEBAR
).pack(
    fill="x",
    padx=15,
    pady=(5, 15)
)


# ============================================================
# 35. SIDEBAR NAVIGATION ACTIONS
# ============================================================

def go_to_dashboard():
    name_entry.focus_set()


def go_to_add_student():
    name_entry.focus_set()
    form_canvas.yview_moveto(0)


def go_to_records():
    search_entry.focus_set()


sidebar_button("▦   Dashboard", go_to_dashboard)
sidebar_button("+   Add Student", go_to_add_student)
sidebar_button("▤   Student Records", go_to_records)
sidebar_button("▣   Class Report", show_class_report)

tk.Label(
    sidebar,
    text="MODULE 01  |  WEEK 01",
    bg=SIDEBAR,
    fg="#C5C9DA",
    font=("Segoe UI", 8, "bold")
).pack(side="bottom", pady=25)


# ============================================================
# 36. RESPONSIVE WINDOW
# ============================================================

def adjust_layout(event=None):
    if event and event.widget != root:
        return

    width = root.winfo_width()

    if width < 1100:
        work_area.grid_columnconfigure(
            0,
            weight=1,
            minsize=240
        )
        work_area.grid_columnconfigure(
            1,
            weight=1,
            minsize=300
        )
    else:
        work_area.grid_columnconfigure(
            0,
            weight=1,
            minsize=270
        )
        work_area.grid_columnconfigure(
            1,
            weight=2,
            minsize=350
        )


root.bind("<Configure>", adjust_layout)


# ============================================================
# 37. INITIALIZE APPLICATION
# ============================================================

update_table()
update_dashboard()

root.mainloop()

# ============================================================
# END OF STUDENT GRADE ANALYZER GUI
# ============================================================
