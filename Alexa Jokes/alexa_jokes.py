import os
import random
import tkinter as tk
from tkinter import messagebox

FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "randomJokes.txt")

BG = "#202020"
FG = "white"
FONT = "Times New Roman"
BTN_BG = "#410000"
PUNCH_FG = "#ffd84d"

def load_jokes(path=FILE):
    """Takes a list of the jokes by loading the randomjokes.txt file"""
    jokes = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if "?" in line:
                setup, punch = line.split("?", 1)
                jokes.append((setup + "?", punch.strip()))
    return jokes

def make_button(parent, text, command, state="normal"):
    """Creates a button that matches the theme"""
    return tk.Button(parent, text=text, command=command, state=state,
                     font=(FONT, 11), bg=BTN_BG, fg=FG,
                     activebackground="#9C0000", activeforeground=FG,
                     disabledforeground="#FFFFFF")

class JokeApp:
    def __init__(self, root, jokes):
        self.jokes, self.current = jokes, None
        root.title("Joke Assistant")
        root.geometry("520x340")
        root.configure(bg=BG)
        self.setup = tk.Label(root, text="", wraplength=460, font=(FONT, 14), bg=BG, fg=FG)
        self.punch = tk.Label(root, text="", wraplength=460, font=(FONT, 14, "italic"),
                              bg=BG, fg=PUNCH_FG)
        make_button(root, "Alexa tell me a Joke", self.new_joke).pack(pady=10)
        self.setup.pack(pady=10)
        self.show_btn = make_button(root, "Show Punchline", self.show_punch, state="disabled")
        self.show_btn.pack(pady=5)
        self.punch.pack(pady=10)
        self.next_btn = make_button(root, "Next Joke", self.new_joke, state="disabled")
        self.next_btn.pack(pady=5)
        make_button(root, "Quit", root.destroy).pack(pady=5)

    def new_joke(self):
        self.current = random.choice(self.jokes)
        self.setup.config(text=self.current[0])
        self.punch.config(text="")
        self.show_btn.config(state="normal")
        self.next_btn.config(state="normal")

    def show_punch(self):
        if self.current:
            self.punch.config(text=self.current[1])

if __name__ == "__main__":
    root = tk.Tk()
    try:
        JokeApp(root, load_jokes())
    except OSError as e:
        messagebox.showerror("Error", f"Could not read jokes file: {e}")
        raise SystemExit
    root.mainloop()