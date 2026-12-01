
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Step 1: Open Chrome browser
driver = webdriver.Chrome()

# Step 2: Open practice website
driver.get("https://the-internet.herokuapp.com/checkboxes")

# Step 3: Maximize browser
driver.maximize_window()

time.sleep(2)

# Step 4: Locate first checkbox
checkbox = driver.find_element(By.XPATH, "(//input[@type='checkbox'])[1]")

# Step 5: Check initial state
print("Initial State:", checkbox.is_selected())

# Step 6: Click checkbox
checkbox.click()

# Step 7: Verify new state
print("After First Click:", checkbox.is_selected())

# Step 8: Click checkbox again
checkbox.click()

# Step 9: Verify original state
print("After Second Click:", checkbox.is_selected())

# Step 10: Close browser
time.sleep(2)
driver.quit()
