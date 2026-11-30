import tkinter as tk
import random
from PIL import ImageTk, Image

# Function to load and display a random joke
def tell_joke():
    global punchline

    with open(r"C:\\Users\\karlg\\Downloads\\02-AlexaJoke\\randomJokes.txt", "r") as file:
        jokes = file.readlines()

    joke = random.choice(jokes)

    setup, punchline = joke.strip().split("?", 1)

    setup_label.config(text=setup + "?")
    punchline_label.config(text="")

def show_punchline():
    punchline_label.config(text=punchline)

def quitApp():
    root.destroy()


# Create the main window
root = tk.Tk()
root.title("Jokes on Me")
root.geometry("625x350")
root.resizable(False, False)

punchline = ""


# Background image
bg_image = Image.open("Frame 1.jpg")
bg_image = bg_image.resize((625, 350))
img = ImageTk.PhotoImage(bg_image)

background = tk.Label(root, image=img)
background.place(x=0, y=0, relwidth=1, relheight=1)


# Main grey pop-up window
popup = tk.Frame(
    root,
    bg="#D3D3D3",
    bd=2,
    relief="solid"
    
)
popup.place(x=138, y=51, width=350, height=248)


# Blue title bar
title_bar = tk.Frame(
    popup,
    bg="#1717A5",
    height=40
)
title_bar.pack(fill="x")
title_bar.pack_propagate(False)


# Title
title_label = tk.Label(
    title_bar,
    text="Joke Found",
    font=("Courier New", 16, "bold"),
    bg="#1717A5",
    fg="white"
)
title_label.pack(side="left", padx=10)


# Close button
close_button = tk.Button(
    title_bar,
    text="X",
    command=quitApp,
    font=("Arial", 12, "bold"),
    bg="#D3D3D3",
    fg="#555555",
    relief="raised",
    bd=2
)
close_button.pack(side="right", padx=5, pady=5)


# Setup label
setup_label = tk.Label(
    popup,
    text="",
    font=("Arial", 12),
    bg="#D3D3D3",
    fg="black",
    wraplength=310,
    justify="center"
)
setup_label.place(x=15, y=65, width=316)


# Punchline label
punchline_label = tk.Label(
    popup,
    text="",
    font=("Arial", 12, "italic"),
    bg="#D3D3D3",
    fg="black",
    wraplength=310,
    justify="center"
)
punchline_label.place(x=15, y=115, width=316)


# Button styling
button_style = {
    "font": ("Arial", 9, "bold"),
    "bg": "#EEEEEE",
    "fg": "black",
    "relief": "raised",
    "bd": 1
}


# Tell joke button
tk.Button(
    popup,
    text="tell joke",
    command=tell_joke,
    **button_style
).place(x=16, y=205, width=100, height=30)


# Show punchline button
tk.Button(
    popup,
    text="show punchline",
    command=show_punchline,
    **button_style
).place(x=123, y=205, width=100, height=30)


# Next joke button
tk.Button(
    popup,
    text="next joke",
    command=tell_joke,
    **button_style
).place(x=230, y=205, width=100, height=30)


# Run application
root.mainloop()