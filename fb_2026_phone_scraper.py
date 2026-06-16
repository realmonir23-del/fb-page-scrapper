import time
import pandas as pd

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

# ==============================
# FACEBOOK LOGIN
# ==============================

FB_EMAIL = "newstartnov24@gmail.com"
FB_PASSWORD = "Realme2pro"

# ==============================
# CHROME SETUP
# ==============================

options = Options()

options.add_argument("--disable-notifications")
options.add_argument("--start-maximized")

service = Service("chromedriver.exe")

driver = webdriver.Chrome(
    service=service,
    options=options
)

# ==============================
# FACEBOOK LOGIN
# ==============================

def login_facebook():

    driver.get("https://www.facebook.com/login")

    time.sleep(5)

    email_input = driver.find_element(By.NAME, "email")
    password_input = driver.find_element(By.NAME, "pass")

    email_input.send_keys(FB_EMAIL)
    password_input.send_keys(FB_PASSWORD)

    password_input.submit()

    print("Waiting for login...")

    time.sleep(15)

# ==============================
# LOAD LINKS
# ==============================

with open("links.txt", "r", encoding="utf-8") as f:

    links = []

    for line in f:

        line = line.strip()

        if line:
            links.append(line)

# ==============================
# CHECK 2026 POSTS
# ==============================

def has_2026_posts(page_source):

    keywords = [

        "2026",
        "January 2026",
        "February 2026",
        "March 2026",
        "April 2026",
        "May 2026",
        "June 2026",
        "July 2026",
        "August 2026",
        "September 2026",
        "October 2026",
        "November 2026",
        "December 2026"

    ]

    page_source = page_source.lower()

    for keyword in keywords:

        if keyword.lower() in page_source:
            return True

    return False

# ==============================
# RESULTS
# ==============================

alive_pages = []

# ==============================
# START
# ==============================

login_facebook()

for link in links:

    try:

        print("Checking:", link)

        driver.get(link)

        time.sleep(8)

        # Scroll to load posts

        for _ in range(3):

            driver.execute_script(
                "window.scrollTo(0, document.body.scrollHeight);"
            )

            time.sleep(3)

        source = driver.page_source

        if has_2026_posts(source):

            print("2026 post found")

            alive_pages.append({

                "page": link

            })

        else:

            print("No 2026 post")

    except Exception as e:

        print("Error:", e)

# ==============================
# SAVE RESULTS
# ==============================

if alive_pages:

    df = pd.DataFrame(alive_pages)

    df.to_csv(
        "alive_pages_2026.csv",
        index=False
    )

    print("Saved alive pages")

else:

    print("No alive pages found")

driver.quit()