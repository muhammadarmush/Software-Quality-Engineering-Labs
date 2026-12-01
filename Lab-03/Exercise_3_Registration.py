
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Step 1: Open Chrome browser
driver = webdriver.Chrome()

# Step 2: Open registration form
driver.get("https://demoqa.com/automation-practice-form")

# Maximize browser
driver.maximize_window()

time.sleep(2)

# Step 3: Enter First Name
first_name = driver.find_element(By.ID, "firstName")
first_name.send_keys("Muhammad")

# Step 4: Enter Last Name
last_name = driver.find_element(By.ID, "lastName")
last_name.send_keys("Armush")

# Step 5: Enter Email
email = driver.find_element(By.ID, "userEmail")
email.send_keys("muhammadarmush017@gmail.com")

# Step 6: Select Gender
gender = driver.find_element(By.XPATH, "//label[@for='gender-radio-1']")
gender.click()

# Step 7: Enter Mobile Number
mobile = driver.find_element(By.ID, "userNumber")
mobile.send_keys("03122247372")

# Step 8: Verify entered values
print("First Name:", first_name.get_attribute("value"))
print("Last Name:", last_name.get_attribute("value"))
print("Email:", email.get_attribute("value"))
print("Mobile:", mobile.get_attribute("value"))

# Step 9: Close browser
time.sleep(3)
driver.quit()
