import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Initialize the WebDriver
driver = webdriver.Chrome()


# Function to log in to the website
def login(url, username, password):
    driver.get(url)
    driver.find_element(By.ID, "username").send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.ID, "loginButton").click()


# Function to recursively load pages and record loading times
def load_pages_and_record_times(url):
    page_times = []

    while True:
        start_time = time.time()

        # Navigate to the page
        driver.get(url)

        # Wait until the page is completely loaded
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "footer"))
        )

        # Calculate loading time
        loading_time = time.time() - start_time
        page_times.append((url, loading_time))
        print(url, loading_time)

        try:
            # Find the "next" button and click it to go to the next page
            next_button = driver.find_element(By.LINK_TEXT, "Next")
            next_url = next_button.get_attribute("href")
            url = next_url
        except Exception as e:
            # Break the loop if no more pages are found
            break

    return page_times


# Function to save data to CSV
def save_to_csv(data, filename):
    df = pd.DataFrame(data, columns=["URL", "Loading Time (seconds)"])
    df.to_csv(filename, index=False)


# Main logic
login_url = "https://unity-alpha.unitedlayer.com/account/login/"
username = "customer@unitedlayer.com"
password = "password@123"

login(login_url, username, password)

start_url = "https://unity-alpha.unitedlayer.com/main#/unityview/root/dashboard"
page_load_times = load_pages_and_record_times(start_url)

save_to_csv(page_load_times, "page_load_times.csv")

# Close the WebDriver
driver.quit()