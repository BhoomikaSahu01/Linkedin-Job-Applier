
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from urllib.parse import quote_plus


def search_jobs():

    print("\n----- LINKEDIN JOB SEARCH -----")

    job_role = input("Enter job role: ")
    location = input("Enter location: ")

    # Create LinkedIn job search URL
    url = (
        "https://www.linkedin.com/jobs/search/?"
        f"keywords={quote_plus(job_role)}"
        f"&location={quote_plus(location)}"
    )

    options = Options()

    driver = webdriver.Chrome(options=options)

    try:

        driver.get(url)

        # Explicit Wait (Maximum 30 seconds)
        wait = WebDriverWait(driver, 10)

        # Wait until page is completely loaded
        wait.until(
            lambda driver: driver.execute_script(
                "return document.readyState"
            ) == "complete"
        )

        print("\nLinkedIn job search opened!")
        print("Please review the available jobs manually.")

        input("\nPress Enter after reviewing jobs...")

    except Exception as e:
        print("Error:", e)

    finally:
        driver.quit()


search_jobs()
