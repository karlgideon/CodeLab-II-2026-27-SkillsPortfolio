import tkinter as tk
from tkinter import messagebox, ttk
from PIL import ImageTk, Image
import random


# Quiz variables
score = 0
question_number = 0
attempts = 0
min_number = 0
max_number = 9
num1 = 0
num2 = 0
operation = '+'
answer = 0


# Add background image to a frame
def add_background(frame):
    background = tk.Label(frame, image=bg_photo)
    background.place(x=0, y=0, relwidth=1, relheight=1)
    background.lower()


# Home page
def home_page():
    delete_pages()

    home_frame = tk.Frame(main_frame, bg='#142D59')

    add_background(home_frame)

    title = tk.Label(
        home_frame, text='MATHS QUIZ',
        font=('Arial', 30, 'bold'),
        bg='#142D59', fg='yellow'
    )
    title.pack(pady=30)

    instructions = tk.Label(
        home_frame,
        text='Select a difficulty level from the left menu.\n\n'
             'You will answer 10 questions with two attempts each.',
        font=('Arial', 14),
        bg='#142D59', fg='white',
        justify='center'
    )
    instructions.pack(pady=20)

    home_frame.pack(expand=True, fill=tk.BOTH)


# Difficulty pages
def easy_page():
    start_quiz('easy')


def medium():
    start_quiz('medium')


def hard():
    start_quiz('hard')


# Generate a random number
def randomInt(min_value, max_value):
    return random.randint(min_value, max_value)


# Randomly choose addition or subtraction
def decideOperation():
    return random.choice(['+', '-'])


# Start quiz based on difficulty
def start_quiz(level):
    global min_number, max_number, score, question_number

    score = 0
    question_number = 0

    if level == 'easy':
        min_number = 0
        max_number = 9
    elif level == 'medium':
        min_number = 10
        max_number = 99
    else:
        min_number = 1000
        max_number = 9999

    display_Problem()


# Display quiz questions
def display_Problem():
    global num1, num2, operation, answer, attempts
    global answer_entry, feedback_label, submit_btn

    # Clear the previous page
    delete_pages()

    # Check if all 10 questions are completed
    if question_number == 10:
        displayResults()
        return

    # Reset attempts for the new question
    attempts = 0

    # Generate random numbers and choose an operation
    num1 = randomInt(min_number, max_number)
    num2 = randomInt(min_number, max_number)
    operation = decideOperation()

    # Avoid negative answers in subtraction questions
    if operation == '-' and num2 > num1:
        num1, num2 = num2, num1

    # Calculate the correct answer
    if operation == '+':
        answer = num1 + num2
    else:
        answer = num1 - num2

    # Create the quiz frame
    quiz_frame = tk.Frame(main_frame)

    add_background(quiz_frame)

    # Display quiz title
    title = tk.Label(
        quiz_frame, text='MATHS QUIZ',
        font=('Arial', 25, 'bold'),
        bg='#142D59', fg='yellow'
    )
    title.pack(pady=20)

    # Display quiz progress
    progress_label = tk.Label(
        quiz_frame, text='Quiz Progress',
        font=('Arial', 12, 'bold'),
        bg='#142D59', fg='white'
    )
    progress_label.pack(pady=(5, 2))

    progress = ttk.Progressbar(
        quiz_frame,
        orient='horizontal',
        length=300,
        mode='determinate',
        maximum=10,
        value=question_number
    )
    progress.pack(pady=5)

    # Display the arithmetic question
    question = tk.Label(
        quiz_frame,
        text=str(num1) + ' ' + operation + ' ' + str(num2) + ' = ?',
        font=('Arial', 30, 'bold'),
        bg='#142D59', fg='white'
    )
    question.pack(pady=20)

    # Create answer entry box
    answer_entry = tk.Entry(
        quiz_frame, font=('Arial', 18),
        justify='center'
    )
    answer_entry.pack(pady=10)

    # Display feedback
    feedback_label = tk.Label(
        quiz_frame, text='',
        font=('Arial', 13),
        bg='#142D59', fg='white'
    )
    feedback_label.pack(pady=10)

    # Display current score
    score_label = tk.Label(
        quiz_frame,
        text='Score: ' + str(score) + ' / 100',
        font=('Arial', 14, 'bold'),
        bg='#142D59', fg='white'
    )
    score_label.pack(pady=5)

    # Create submit button
    submit_btn = tk.Button(
        quiz_frame, text='Submit Answer',
        font=('Arial', 13, 'bold'),
        bg='white', fg='#142D59', bd=0,
        command=check_answer
    )
    submit_btn.pack(pady=15)

    quiz_frame.pack(expand=True, fill=tk.BOTH)


# Check if the answer is correct
def isCorrect(user_answer):
    return user_answer == answer


# Check user's answer
def check_answer():
    global score, attempts, question_number

    try:
        user_answer = int(answer_entry.get())
    except ValueError:
        feedback_label.config(
            text='Please enter a valid number.',
            fg='white'
        )
        return

    attempts += 1

    if isCorrect(user_answer):
        if attempts == 1:
            score += 10
            feedback_label.config(
                text='Correct! +10 points.',
                fg='white'
            )
        else:
            score += 5
            feedback_label.config(
                text='Correct! +5 points.',
                fg='white'
            )

        question_number += 1
        submit_btn.config(state=tk.DISABLED)
        root.after(1000, display_Problem)

    else:
        if attempts == 1:
            feedback_label.config(
                text='Incorrect! Try again.',
                fg='white'
            )
            answer_entry.delete(0, tk.END)
        else:
            feedback_label.config(
                text='Incorrect! The answer was ' + str(answer),
                fg='white'
            )
            question_number += 1
            submit_btn.config(state=tk.DISABLED)
            root.after(1500, display_Problem)


# Display final results
def displayResults():
    delete_pages()

    if score > 90:
        grade = 'A+'
    elif score >= 80:
        grade = 'A'
    elif score >= 70:
        grade = 'B'
    elif score >= 60:
        grade = 'C'
    elif score >= 50:
        grade = 'D'
    else:
        grade = 'F'

    result_frame = tk.Frame(main_frame, bg='#142D59')

    add_background(result_frame)

    title = tk.Label(
        result_frame, text='QUIZ COMPLETED!',
        font=('Arial', 28, 'bold'),
        bg='#142D59', fg='white'
    )
    title.pack(pady=30)

    result = tk.Label(
        result_frame,
        text='Your Score: ' + str(score) + ' / 100\n\n'
             'Your Grade: ' + grade,
        font=('Arial', 20),
        bg='#142D59', fg='white'
    )
    result.pack(pady=20)

    replay_btn = tk.Button(
        result_frame, text='Take Quiz Again',
        font=('Arial', 14, 'bold'),
        bg='white', fg='#142D59', bd=0,
        command=askReplay
    )
    replay_btn.pack(pady=20)

    result_frame.pack(expand=True, fill=tk.BOTH)


# Ask if user wants to take the quiz again
def askReplay():
    replay = messagebox.askyesno(
        'Take Quiz Again',
        'Do you want to take the quiz again?'
    )

    if replay:
        home_page()
    else:
        root.destroy()


# Delete previous page contents
def delete_pages():
    for frame in main_frame.winfo_children():
        frame.destroy()


# Main window
root = tk.Tk()
root.geometry('800x500')
root.resizable(False, False)
root.title('Maths Quiz')

# Load background image
bg_image = Image.open('Frame 3.jpg')
bg_image = bg_image.resize((700, 500))
bg_photo = ImageTk.PhotoImage(bg_image)

# Left navigation frame
options_frame = tk.Frame(
    root, bg='#0B1D3A',
    highlightbackground='#0B1D3A',
    highlightthickness=1
)

home_btn = tk.Button(
    options_frame, text='Home',
    font=('Arial', 12, 'bold'),
    fg='white', bg='#0B1D3A', bd=0,
    command=home_page
)
home_btn.place(x=10, y=50, width=100)

easy_btn = tk.Button(
    options_frame, text='Easy',
    font=('Arial', 12, 'bold'),
    fg='white', bg='#0B1D3A', bd=0,
    command=easy_page
)
easy_btn.place(x=10, y=100, width=100)

medium_btn = tk.Button(
    options_frame, text='Medium',
    font=('Arial', 12, 'bold'),
    fg='white', bg='#0B1D3A', bd=0,
    command=medium
)
medium_btn.place(x=10, y=150, width=100)

hard_btn = tk.Button(
    options_frame, text='Hard',
    font=('Arial', 12, 'bold'),
    fg='white', bg='#0B1D3A', bd=0,
    command=hard
)
hard_btn.place(x=10, y=200, width=100)

options_frame.pack(side=tk.LEFT, fill=tk.Y)
options_frame.configure(width=120)
options_frame.pack_propagate(False)


# Right content frame
main_frame = tk.Frame(
    root, bg='#142D59',
    highlightbackground='#0B1D3A',
    highlightthickness=2
)
main_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

home_page()

root.mainloop()
