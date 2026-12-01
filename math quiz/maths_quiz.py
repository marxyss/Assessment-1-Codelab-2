import random
import tkinter as tk
from tkinter import messagebox

QUESTIONS = 10
BG = "#202020"
FG = "white"
FONT = "Times New Roman"
BTN_BG = "#410000"

def displayMenu(frame, on_select):
    """Show the difficulty menu; on_select(level) is called on click."""
    for w in frame.winfo_children():
        w.destroy()
    tk.Label(frame, text="DIFFICULTY LEVEL", font=(FONT, 18, "bold"),
             bg=BG, fg=FG).pack(pady=10)
    for level, name in enumerate(("Easy", "Moderate", "Advanced"), start=1):
        tk.Button(frame, text=f"{level}. {name}", width=20, font=(FONT, 11),
                  bg=BTN_BG, fg=FG, activebackground="#000000", activeforeground=FG,
                  command=lambda l=level: on_select(l)).pack(pady=4)

def randomInt(level):
    """Gives the user a random number with 1,2 or 4 digits which depends on the users difficulty choice"""
    low, high = {1: (1, 9), 2: (10, 99), 3: (1000, 9999)}[level]
    return random.randint(low, high)

def decideOperation():
    """Randomly gives the user a + or - question"""
    return random.choice("+-")

def displayProblem(state, widgets):
    """generates and give the user a new problem"""
    state["a"], state["b"] = randomInt(state["level"]), randomInt(state["level"])
    state["op"] = decideOperation()
    state["attempt"] = 1
    widgets["progress"].config(text=f"Question {state['q']} of {QUESTIONS}   Score: {state['score']}")
    widgets["problem"].config(text=f"{state['a']} {state['op']} {state['b']} =")
    widgets["entry"].delete(0, tk.END)
    widgets["entry"].focus()

def isCorrect(state, answer):
    """This code checks the answer if they're correct"""
    expected = state["a"] + state["b"] if state["op"] == "+" else state["a"] - state["b"]
    if answer == expected:
        state["score"] += 10 if state["attempt"] == 1 else 5
        messagebox.showinfo("Result", "Correct!")
        return True
    messagebox.showinfo("Result", "Wrong answer." + (" Try once more!" if state["attempt"] == 1 else
                                                     f" The answer was {expected}."))
    return False

def displayResults(score):
    """Shows the final result out of a hundred and shows the rank"""
    for limit, rank in ((90, "A+"), (80, "A"), (70, "B"), (60, "C"), (50, "D")):
        if score >= limit:
            break
    else:
        rank = "F"
    messagebox.showinfo("Final Results", f"Your score: {score}/100\nRank: {rank}")
    return rank

class QuizApp:
    def __init__(self, root):
        self.root = root
        root.title("Maths Quiz")
        root.geometry("380x300")
        root.configure(bg=BG)
        self.menu = tk.Frame(root, bg=BG)
        self.quiz = tk.Frame(root, bg=BG)
        self.widgets = {
            "progress": tk.Label(self.quiz, font=(FONT, 11), bg=BG, fg=FG),
            "problem": tk.Label(self.quiz, font=(FONT, 26, "bold"), bg=BG, fg=FG),
            "entry": tk.Entry(self.quiz, font=(FONT, 16), justify="center",
                              bg=BTN_BG, fg=FG, insertbackground=FG),
        }
        for w in self.widgets.values():
            w.pack(pady=8)
        tk.Button(self.quiz, text="Submit", font=(FONT, 11), bg=BTN_BG, fg=FG,
                  activebackground="#555555", activeforeground=FG,
                  command=self.submit).pack(pady=6)
        root.bind("<Return>", lambda e: self.submit() if self.quiz.winfo_ismapped() else None)
        self.show_menu()

    def show_menu(self):
        self.quiz.pack_forget()
        displayMenu(self.menu, self.start)
        self.menu.pack(expand=True)

    def start(self, level):
        self.state = {"level": level, "score": 0, "q": 1}
        self.menu.pack_forget()
        self.quiz.pack(expand=True)
        displayProblem(self.state, self.widgets)

    def submit(self):
        s = self.state
        try:
            answer = int(self.widgets["entry"].get())
        except ValueError:
            messagebox.showwarning("Invalid", "Please enter a whole number.")
            return
        if isCorrect(s, answer):
            self.next_question()
        elif s["attempt"] == 1:
            s["attempt"] = 2
            self.widgets["entry"].delete(0, tk.END)
        else:
            self.next_question()

    def next_question(self):
        if self.state["q"] >= QUESTIONS:
            displayResults(self.state["score"])
            if messagebox.askyesno("Play again?", "Would you like to play again?"):
                self.show_menu()
            else:
                self.root.destroy()
            return
        self.state["q"] += 1
        displayProblem(self.state, self.widgets)

if __name__ == "__main__":
    root = tk.Tk()
    QuizApp(root)
    root.mainloop()