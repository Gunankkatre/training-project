from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

LOGIN_URL = "https://practicetestautomation.com/practice-test-login/"
USERNAME = "student"
PASSWORD = "Password123"


driver = webdriver.Chrome()
driver.get(LOGIN_URL)
print("Opened login page")

time.sleep(3)

driver.find_element(By.ID, "username").send_keys(USERNAME)
driver.find_element(By.ID, "password").send_keys(PASSWORD)
driver.find_element(By.ID, "submit").click()

time.sleep(2)

h1_element = driver.find_element(By.CLASS_NAME, "post-title")
if h1_element.text.strip() == "Logged In Successfully":
    print("Logged in successfully")
else:
    print(f"Unexpected heading: {h1_element.text}")
time.sleep(3)
driver.quit()