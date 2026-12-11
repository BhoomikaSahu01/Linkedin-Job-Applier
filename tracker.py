
import pandas as pd
import os
from datetime import datetime

FILE = "data/applications.csv"

# Create data folder
os.makedirs("data", exist_ok=True)


# Function to save job details
def save_job():

    job = input("Enter job title: ")
    company = input("Enter company name: ")
    location = input("Enter location: ")
    status = input("Enter application status: ")

    new_job = {
        "Job Title": job,
        "Company": company,
        "Location": location,
        "Status": status,
        "Date": datetime.now().strftime("%d-%m-%Y %H:%M")
    }

    if os.path.exists(FILE):
        df = pd.read_csv(FILE)
        df = pd.concat(
            [df, pd.DataFrame([new_job])],
            ignore_index=True
        )
    else:
        df = pd.DataFrame([new_job])

    df.to_csv(FILE, index=False)

    print("\nJob saved successfully!")


# Function to display saved jobs
def view_jobs():

    if os.path.exists(FILE):

        df = pd.read_csv(FILE)

        print("\n----- APPLICATION HISTORY -----")

        print(df.to_string(index=False))

    else:
        print("No job records found.")
