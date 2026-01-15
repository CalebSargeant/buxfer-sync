import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

# Set up Chrome options for headless mode
chrome_options = Options()
chrome_options.add_argument("--headless")  # Runs Chrome in headless mode
chrome_options.add_argument("--no-sandbox")  # Bypass OS security model
chrome_options.add_argument("--disable-dev-shm-usage")  # Overcome limited resources in containers
chrome_options.add_argument("--disable-gpu")  # Needed for headless mode on some systems
chrome_options.add_argument("--window-size=1920x1080")  # Ensures elements load correctly
chrome_options.binary_location = "/usr/bin/chromium"  # Use Chromium instead of Chrome

# Set up the driver
service = Service("/usr/bin/chromedriver")
driver = webdriver.Chrome(service=service, options=chrome_options)

# Open Buxfer login page
driver.get("https://www.buxfer.com/login")

# Wait for the cookie banner and remove it
try:
    WebDriverWait(driver, 5).until(
        EC.presence_of_element_located((By.CLASS_NAME, "cc-window"))
    )
    driver.execute_script("document.querySelector('.cc-window').remove();")
    print("Cookie consent banner removed.")
except:
    print("No cookie consent banner found.")

# Locate login elements
email_input = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.NAME, "email"))
)
password_input = driver.find_element(By.NAME, "password")

# Enter credentials from environment variables
email = os.environ.get("BUXFER_EMAIL")
password = os.environ.get("BUXFER_PASSWORD")

if not email or not password:
    raise ValueError("BUXFER_EMAIL and BUXFER_PASSWORD environment variables must be set")

print(f"Entering credentials for: {email}")
email_input.send_keys(email)
password_input.send_keys(password)

print("Submitting login form...")

# Submit the form using the password field
password_input.submit()

import time
time.sleep(3)  # Give it a moment to process

# Check for error messages
try:
    error_msg = driver.find_element(By.CLASS_NAME, "error")
    print(f"ERROR on page: {error_msg.text}")
except:
    pass

print("Waiting for login to complete...")

# Wait for the dashboard to load - try URL change first
try:
    WebDriverWait(driver, 15).until(
        lambda d: "login" not in d.current_url
    )
    print(f"Redirected to: {driver.current_url}")
except:
    print(f"Still at: {driver.current_url}")
    print("Taking screenshot for debugging...")
    driver.save_screenshot("/tmp/buxfer_login_failed.png")
    driver.quit()
    raise

print("Login successful.")

# Wait for the sync button to appear
try:
    sync_button = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CLASS_NAME, "syncAction"))
    )
    print("Sync button found, clicking with JavaScript...")
    driver.execute_script("arguments[0].click();", sync_button)
    print("Sync button clicked.")
except Exception as e:
    print(f"Could not find sync button: {e}")
    driver.save_screenshot("/tmp/buxfer_no_sync_button.png")

# Optional: Wait for sync to complete (adjust class name if needed)
try:
    WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.CLASS_NAME, "syncCompleteMessage"))
    )
    print("Sync complete!")
except:
    print("Sync completion not detected, but click was performed.")

# Debugging: Print all sync buttons found
sync_buttons = driver.find_elements(By.CLASS_NAME, "syncAction")
print(f"Found {len(sync_buttons)} sync buttons.")

for btn in sync_buttons:
    print(btn.get_attribute("outerHTML"))

# Close browser after sync
driver.quit()
