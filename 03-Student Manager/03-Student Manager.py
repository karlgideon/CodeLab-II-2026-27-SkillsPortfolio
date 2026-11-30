import tkinter as tk
from tkinter import messagebox, simpledialog
from PIL import ImageTk, Image

FILE_NAME = "studentMarks.txt"
students = []


# Load student records from file
def load_students():
    students.clear()

    try:
        with open(FILE_NAME, "r") as file:
            lines = file.readlines()

        for line in lines[1:]:
            data = line.strip().split(",")

            if len(data) == 6:
                students.append([
                    data[0], data[1],
                    int(data[2]), int(data[3]),
                    int(data[4]), int(data[5])
                ])

    except FileNotFoundError:
        messagebox.showerror("Error", "studentMarks.txt not found!")


# Calculate coursework total
def calculate_total(student):
    return student[2] + student[3] + student[4]


# Calculate overall percentage
def calculate_percentage(student):
    total = calculate_total(student) + student[5]
    return (total / 160) * 100


# Calculate student grade
def calculate_grade(percentage):
    if percentage >= 70:
        return "A"
    elif percentage >= 60:
        return "B"
    elif percentage >= 50:
        return "C"
    elif percentage >= 40:
        return "D"
    else:
        return "F"


# Display student records
def display_records(records, summary=False):
    output.delete("1.0", tk.END)

    output.insert(tk.END, "STUDENT RECORDS\n")
    output.insert(tk.END, "-" * 75 + "\n")

    output.insert(
        tk.END,
        f"{'Name':<20}{'Number':<12}{'Coursework':<12}"
        f"{'Exam':<10}{'Percentage':<12}{'Grade'}\n"
    )

    output.insert(tk.END, "-" * 75 + "\n")

    for student in records:
        percentage = calculate_percentage(student)
        grade = calculate_grade(percentage)

        output.insert(
            tk.END,
            f"{student[1]:<20}{student[0]:<12}"
            f"{calculate_total(student):<12}{student[5]:<10}"
            f"{percentage:.2f}%{'':<7}{grade}\n"
        )

    if summary and records:
        average = sum(
            calculate_percentage(s) for s in records
        ) / len(records)

        output.insert(tk.END, "\n" + "-" * 75 + "\n")
        output.insert(tk.END, f"Number of students: {len(records)}\n")
        output.insert(tk.END, f"Class average: {average:.2f}%\n")


# View all student records
def view_all():
    if students:
        display_records(students, True)
    else:
        messagebox.showinfo("Student Manager", "No student records found.")


# Search for a student by number
def find_student():
    student_code = simpledialog.askstring(
        "Find Student", "Enter student number:"
    )

    if not student_code:
        return None

    for student in students:
        if student[0] == student_code:
            return student

    messagebox.showerror("Not Found", "Student not found.")
    return None


# Display an individual student
def view_individual():
    student = find_student()

    if student:
        display_records([student])


# Display the student with the highest mark
def highest_student():
    if students:
        highest = max(students, key=calculate_percentage)
        display_records([highest])
    else:
        messagebox.showinfo("Student Manager", "No student records found.")


# Display the student with the lowest mark
def lowest_student():
    if students:
        lowest = min(students, key=calculate_percentage)
        display_records([lowest])
    else:
        messagebox.showinfo("Student Manager", "No student records found.")


# Display the home page
def home_page():
    output.delete("1.0", tk.END)

    output.insert(tk.END, "WELCOME TO STUDENT MANAGER\n")
    output.insert(tk.END, "=" * 75 + "\n\n")
    output.insert(tk.END, "System ready.\n\n")
    output.insert(tk.END, "Select an option from the menu.\n\n")
    output.insert(tk.END, "AVAILABLE FUNCTIONS:\n")
    output.insert(tk.END, "- View all student records\n")
    output.insert(tk.END, "- Search for an individual student\n")
    output.insert(tk.END, "- Display the highest overall mark\n")
    output.insert(tk.END, "- Display the lowest overall mark\n\n")
    output.insert(tk.END, f"Loaded student records: {len(students)}\n")


root = tk.Tk()
root.title("Student Manager")
root.geometry("850x500")
root.resizable(False, False)
root.configure(bg="#C0C0C0")

# Sidebar
sidebar = tk.Frame(root, bg="#C0C0C0", width=155)
sidebar.pack(side=tk.LEFT, fill=tk.Y)
sidebar.pack_propagate(False)

menu_title = tk.Label(
    sidebar,
    text="MENU",
    font=("Arial", 13, "bold"),
    bg="#000080",
    fg="white"
)
menu_title.pack(fill=tk.X, padx=8, pady=(15, 20), ipady=8)

menu_options = [
    ("Home", home_page),
    ("View All Records", view_all),
    ("Individual Record", view_individual),
    ("Highest Mark", highest_student),
    ("Lowest Mark", lowest_student)
]

for text, command in menu_options:
    tk.Button(
        sidebar,
        text=text,
        command=command,
        font=("Arial", 9, "bold"),
        bg="#C0C0C0",
        fg="black",
        relief="raised",
        bd=2,
        height=2
    ).pack(fill=tk.X, padx=8, pady=5)

# Main area
main_frame = tk.Frame(root)
main_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

bg_image = Image.open("windows.png")
bg_image = bg_image.resize((695, 500))
bg_photo = ImageTk.PhotoImage(bg_image)

background = tk.Label(main_frame, image=bg_photo)
background.place(x=0, y=0, relwidth=1, relheight=1)

title = tk.Label(
    main_frame,
    text="STUDENT MANAGER",
    font=("Arial", 18, "bold"),
    bg="#C0C0C0",
    fg="#000080"
)
title.pack(pady=(15, 10))

output = tk.Text(
    main_frame,
    font=("Courier New", 9),
    bg="white",
    fg="black",
    wrap="none",
    bd=3,
    relief="sunken"
)
output.pack(padx=15, pady=10, fill=tk.BOTH, expand=True)

load_students()
home_page()

root.mainloop()
