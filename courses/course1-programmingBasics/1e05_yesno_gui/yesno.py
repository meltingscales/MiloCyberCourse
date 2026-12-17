"""1e0.5: your first GUI, with tkinter (comes with Python).

A window with a question, a "Yes" button and a "No" button.
  * clicking Yes changes the label's text to exactly:  Awesome!
  * clicking No closes the window

Run it:  python yesno.py
Reading: https://docs.python.org/3/library/tkinter.html  and  https://tkdocs.com/tutorial/
"""
import tkinter as tk


class YesNoApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        root.title("Yes or No?")
        self.label = tk.Label(root, text="Do you like cyber security?", font=("Arial", 14))
        self.label.pack(padx=20, pady=10)

        # FILLMEIN: create self.yes_button: a tk.Button with text "Yes" whose command is self.on_yes, and pack() it
        # FILLMEIN: create self.no_button: a tk.Button with text "No" whose command is self.on_no, and pack() it

    def on_yes(self):
        # FILLMEIN hint: self.label.config(text=...)
        raise NotImplementedError("FILLMEIN")

    def on_no(self):
        # FILLMEIN hint: windows are destroyed, not closed
        raise NotImplementedError("FILLMEIN")


if __name__ == "__main__":
    root = tk.Tk()
    YesNoApp(root)
    root.mainloop()
