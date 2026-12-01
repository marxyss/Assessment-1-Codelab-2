import os
import tkinter as tk
from tkinter import colorchooser, messagebox, simpledialog

FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "studentMarks.txt")
MAX_MARKS = 160  

"""Lets the user choose what their design looks like"""
DEFAULT_BG = "#410000"
DEFAULT_FONT = "Times New Roman"
FONTS = ["Courier", "Verdana", "Arial", "Georgia", "Times New Roman", "Comic Sans MS"]
SIZES = [10, 11, 12, 14, 16]
PRESETS = {"Black": "#000000", "Dark blue": "#0b1d3a", "Dark green": "#0f2b1a",
           "White": "#ffffff", "Light blue": "#dff0ff", "Cream": "#fff3d6"}


def text_colour_for(bg):
    r, g, b = [c // 256 for c in (tk._default_root.winfo_rgb(bg))]
    return "black" if (0.299 * r + 0.587 * g + 0.114 * b) > 140 else "white"


def load_students(path=FILE):
    students = []
    with open(path, encoding="utf-8") as f:
        f.readline()
        for line in f:
            p = [x.strip() for x in line.split(",")]
            if len(p) == 6:
                students.append({"code": int(p[0]), "name": p[1],
                                 "cw": [int(x) for x in p[2:5]], "exam": int(p[5])})
    return students


def save_students(students, path=FILE):
    with open(path, "w", encoding="utf-8") as f:
        f.write(f"{len(students)}\n")
        for s in students:
            f.write(f"{s['code']},{s['name']},{','.join(map(str, s['cw']))},{s['exam']}\n")


def coursework(s): return sum(s["cw"])
def total(s): return coursework(s) + s["exam"]
def percent(s): return total(s) / MAX_MARKS * 100


def grade(s):
    p = percent(s)
    return "A" if p >= 70 else "B" if p >= 60 else "C" if p >= 50 else "D" if p >= 40 else "F"


def fmt(s):
    return (f"Name: {s['name']}\nNumber: {s['code']}\nCoursework total: {coursework(s)}/60\n"
            f"Exam mark: {s['exam']}/100\nOverall: {percent(s):.1f}%\nGrade: {grade(s)}\n" + "-" * 36 + "\n")


class App:
    def __init__(self, root):
        self.students = load_students()
        root.title("Student Manager")
        root.geometry("640x520")
        self.root = root
        self.bg, self.font, self.size = DEFAULT_BG, DEFAULT_FONT, 11
        self.build_menu(root)
        bar = tk.Frame(root)
        self.bar = bar
        self.btns = []
        bar.pack(fill="x", padx=6, pady=6)
        buttons = [("1. View all", self.view_all), ("2. Individual", self.view_one),
                   ("3. Highest", self.highest), ("4. Lowest", self.lowest),
                   ("5. Sort", self.sort), ("6. Add", self.add),
                   ("7. Delete", self.delete), ("8. Update", self.update)]
        for i, (t, c) in enumerate(buttons):
            b = tk.Button(bar, text=t, command=c)
            b.grid(row=i // 4, column=i % 4, sticky="ew", padx=2, pady=2)
            self.btns.append(b)
            bar.columnconfigure(i % 4, weight=1)
        self.out = tk.Text(root, state="disabled")
        self.out.pack(fill="both", expand=True, padx=6, pady=6)
        self.apply_theme()

    def build_menu(self, root):
        """The code for the menu bar and for the fonts and color"""
        menubar = tk.Menu(root)
        bg_menu = tk.Menu(menubar, tearoff=0)
        for name, colour in PRESETS.items():
            bg_menu.add_command(label=name, command=lambda c=colour: self.set_bg(c))
        bg_menu.add_separator()
        bg_menu.add_command(label="Custom colour...", command=self.pick_bg)
        font_menu = tk.Menu(menubar, tearoff=0)
        for f in FONTS:
            font_menu.add_command(label=f, command=lambda f=f: self.set_font(f))
        size_menu = tk.Menu(menubar, tearoff=0)
        for n in SIZES:
            size_menu.add_command(label=str(n), command=lambda n=n: self.set_size(n))
        menubar.add_cascade(label="Background", menu=bg_menu)
        menubar.add_cascade(label="Font", menu=font_menu)
        menubar.add_cascade(label="Size", menu=size_menu)
        root.config(menu=menubar)

    def apply_theme(self):
        """Applies the current bg, text color and font"""
        fg = text_colour_for(self.bg)
        self.root.configure(bg=self.bg)
        self.bar.configure(bg=self.bg)
        for b in self.btns:
            b.configure(font=(self.font, 10), highlightbackground=self.bg)
        self.out.configure(bg=self.bg, fg=fg, insertbackground=fg,
                           font=(self.font, self.size))

    def set_bg(self, colour):
        self.bg = colour
        self.apply_theme()

    def pick_bg(self):
        colour = colorchooser.askcolor(title="Choose background colour")[1]
        if colour:
            self.set_bg(colour)

    def set_font(self, name):
        self.font = name
        self.apply_theme()

    def set_size(self, size):
        self.size = size
        self.apply_theme()

    def show(self, text):
        self.out.config(state="normal")
        self.out.delete("1.0", tk.END)
        self.out.insert(tk.END, text)
        self.out.config(state="disabled")

    def report(self, students):
        if not students:
            return "No records.\n"
        text = "".join(fmt(s) for s in students)
        avg = sum(percent(s) for s in students) / len(students)
        return text + f"Students in class: {len(students)}\nAverage percentage: {avg:.1f}%\n"

    def find(self, query):
        q = str(query).strip().lower()
        for s in self.students:
            if str(s["code"]) == q or s["name"].lower() == q:
                return s
        return None

    def pick(self, title):
        q = simpledialog.askstring(title, "Enter student name or number:")
        if q is None:
            return None
        s = self.find(q)
        if not s:
            messagebox.showerror("Not found", "No matching student.")
        return s

    def view_all(self): self.show(self.report(self.students))

    def view_one(self):
        s = self.pick("View student")
        if s: self.show(fmt(s))

    def highest(self):
        if self.students: self.show(fmt(max(self.students, key=total)))

    def lowest(self):
        if self.students: self.show(fmt(min(self.students, key=total)))

    def sort(self):
        key = simpledialog.askstring("Sort", "Sort by (name / number / mark):")
        if not key: return
        keys = {"name": lambda s: s["name"].lower(), "number": lambda s: s["code"], "mark": percent}
        if key.lower() not in keys:
            messagebox.showerror("Invalid", "Choose name, number or mark."); return
        desc = messagebox.askyesno("Order", "Descending order? (No = ascending)")
        self.show(self.report(sorted(self.students, key=keys[key.lower()], reverse=desc)))

    def ask_record(self, s=None):
        d = s or {"code": 1000, "name": "", "cw": [0, 0, 0], "exam": 0}
        name = simpledialog.askstring("Name", "Student name:", initialvalue=d["name"])
        if not name: return None
        code = simpledialog.askinteger("Number", "Student number (1000-9999):",
                                       initialvalue=d["code"], minvalue=1000, maxvalue=9999)
        if code is None: return None
        if any(x["code"] == code and x is not s for x in self.students):
            messagebox.showerror("Duplicate", "That student number already exists."); return None
        cw = []
        for i in range(3):
            m = simpledialog.askinteger("Coursework", f"Coursework mark {i + 1} (0-20):",
                                        initialvalue=d["cw"][i], minvalue=0, maxvalue=20)
            if m is None: return None
            cw.append(m)
        exam = simpledialog.askinteger("Exam", "Exam mark (0-100):", initialvalue=d["exam"],
                                       minvalue=0, maxvalue=100)
        if exam is None: return None
        return {"code": code, "name": name.strip().replace(",", ""), "cw": cw, "exam": exam}

    def add(self):
        rec = self.ask_record()
        if rec:
            self.students.append(rec); save_students(self.students); self.show("Added:\n" + fmt(rec))

    def delete(self):
        s = self.pick("Delete student")
        if s and messagebox.askyesno("Confirm", f"Delete {s['name']}?"):
            self.students.remove(s); save_students(self.students); self.show(f"Deleted {s['name']}.\n")

    def update(self):
        s = self.pick("Update student")
        if s:
            rec = self.ask_record(s)
            if rec:
                s.update(rec); save_students(self.students); self.show("Updated:\n" + fmt(s))

if __name__ == "__main__":
    root = tk.Tk()
    App(root)
    root.mainloop()

