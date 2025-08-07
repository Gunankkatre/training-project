from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
import time

# Setup driver
driver = webdriver.Chrome()
driver.maximize_window()

# 1. ✅ Verify Page Title
driver.get("https://www.google.com")
assert "Google" in driver.title
print("✅ Page title verification passed.")

# 2. ✅ Verify URL after Navigation
expected_url = "https://www.google.com/"
actual_url = driver.current_url
assert actual_url.startswith(expected_url)
print("✅ URL after navigation is correct.")

# 3. ✅ Check Login Success (example: dummy login page)
# Replace URL below with actual test login page
driver.get("https://practicetestautomation.com/practice-test-login/")
driver.find_element(By.ID, "username").send_keys("student")
driver.find_element(By.ID, "password").send_keys("Password123")
driver.find_element(By.ID, "submit").click()

# Assert login success by checking for welcome message
success_text = driver.find_element(By.TAG_NAME, "h1").text
assert "Logged In Successfully" in success_text
print("✅ Login success test passed.")

# 4. ✅ Check Login Failure
driver.get("https://practicetestautomation.com/practice-test-login/")
driver.find_element(By.ID, "username").send_keys("wronguser")
driver.find_element(By.ID, "password").send_keys("wrongpass")
driver.find_element(By.ID, "submit").click()

# Assert error message is visible
error_message = driver.find_element(By.ID, "error").text
assert "Your username is invalid!" in error_message or "Your password is invalid!" in error_message
print("✅ Login failure test passed.")

# 5. ✅ Check Button Enable/Disable State
driver.get("https://www.w3schools.com/tags/tryit.asp?filename=tryhtml_button_disabled")
driver.switch_to.frame("iframeResult")

button = driver.find_element(By.XPATH, "//button[text()='Click Me']")
if button.is_enabled():
    print("✅ Button is enabled.")
else:
    print("✅ Button is disabled.")

# Done
driver.quit()