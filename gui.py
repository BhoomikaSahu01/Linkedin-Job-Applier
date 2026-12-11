
# import tkinter as tk
# from tkinter import messagebox

# from job_search import search_jobs
# from tracker import save_job, view_jobs


# root = tk.Tk()

# root.title("Automated LinkedIn Job Applier")

# root.geometry("600x400")

# heading = tk.Label(
#     root,
#     text="Automated LinkedIn Job Applier",
#     font=("Arial", 20, "bold")
# )

# heading.pack(pady=20)


# def open_search():
#     search_jobs()


# def save_details():
#     save_job()


# def show_history():
#     view_jobs()


# search_button = tk.Button(
#     root,
#     text="Search Jobs",
#     command=open_search
# )

# search_button.pack(pady=10)


# save_button = tk.Button(
#     root,
#     text="Save Job Details",
#     command=save_details
# )

# save_button.pack(pady=10)


# history_button = tk.Button(
#     root,
#     text="View Applications",
#     command=show_history
# )

# history_button.pack(pady=10)


# root.mainloop()

import tkinter as tk
from tkinter import messagebox, simpledialog
import threading
import webbrowser
from urllib.parse import quote_plus
import os
from dotenv import load_dotenv

load_dotenv()
job_role = os.getenv("JOB_ROLE", "Python Developer")
location = os.getenv("LOCATION", "Indore")

root = tk.Tk()
root.title("Automated LinkedIn Job Applier")
root.geometry("600x400")

heading = tk.Label(root, text="Automated LinkedIn Job Applier", font=("Arial", 20, "bold"))
heading.pack(pady=20)

def open_search():
    def run():
        url = f"https://www.linkedin.com/jobs/search/?keywords={quote_plus(job_role)}&location={quote_plus(location)}"
        webbrowser.open(url)
    threading.Thread(target=run, daemon=True).start()
    messagebox.showinfo("Opened", "LinkedIn Jobs Chrome me khul gaya!")

def save_details():
    company = simpledialog.askstring("Save Job", "Company ka naam likho:")
    if not company:
        return
    title = simpledialog.askstring("Save Job", "Job Title likho:")
    if not title:
        return
    with open("applied_jobs.txt", "a") as f:
        f.write(f"{company} - {title}\n")
    messagebox.showinfo("Saved", f"Save ho gaya: {company} - {title}")

def show_history():
    if not os.path.exists("applied_jobs.txt"):
        messagebox.showinfo("History", "Abhi koi job save nahi hui.")
        return
    with open("applied_jobs.txt") as f:
        data = f.read()
    messagebox.showinfo("Saved Jobs", data)

search_button = tk.Button(root, text="Search Jobs", command=open_search, width=25, height=2)
search_button.pack(pady=10)

save_button = tk.Button(root, text="Save Job Details", command=save_details, width=25, height=2)
save_button.pack(pady=10)

history_button = tk.Button(root, text="View Applications", command=show_history, width=25, height=2)
history_button.pack(pady=10)

root.mainloop()

#python main.py
