
# from selenium import webdriver
# from selenium.webdriver.chrome.options import Options

# options = Options()

# driver = webdriver.Chrome(options=options)

# # Open LinkedIn
# driver.get("https://www.linkedin.com")

# print("LinkedIn opened successfully")

# # Keep browser open until you close it
# input("Press Enter to close browser...")

#driver.quit()


from job_search import search_jobs
from tracker import save_job, view_jobs


def main():

    while True:

        print("\n================================")
        print(" AUTOMATED LINKEDIN JOB APPLIER")
        print("================================")

        print("1. Search Jobs")
        print("2. Save Job Details")
        print("3. View Applied Jobs")
        print("4. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            search_jobs()

        elif choice == "2":

            save_job()

        elif choice == "3":

            view_jobs()

        elif choice == "4":

            print("Thank you for using the application!")
            break

        else:

            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()


