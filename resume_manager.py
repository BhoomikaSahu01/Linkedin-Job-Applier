import os
import tkinter as tk
from tkinter import filedialog


def select_resume():

    root = tk.Tk()
    root.withdraw()

    resume_path = filedialog.askopenfilename(
        title="Select Your Resume",
        filetypes=[
            ("PDF Files", "*.pdf"),
            ("All Files", "*.*")
        ]
    )

    if resume_path:

        print("Resume selected successfully!")
        print(resume_path)

        return resume_path

    else:

        print("No resume selected")
        return None
