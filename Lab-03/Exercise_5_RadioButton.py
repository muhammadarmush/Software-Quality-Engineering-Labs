
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Step 1: Open Chrome browser
driver = webdriver.Chrome()

# Step 2: Open radio button practice website
driver.get("https://demoqa.com/radio-button")

# Step 3: Maximize browser
driver.maximize_window()

time.sleep(2)

# Step 4: Locate radio buttons
yes_radio = driver.find_element(By.ID, "yesRadio")
impressive_radio = driver.find_element(By.ID, "impressiveRadio")
no_radio = driver.find_element(By.ID, "noRadio")

# Step 5: Select Yes option
yes_label = driver.find_element(By.XPATH, "//label[@for='yesRadio']")
yes_label.click()

# Step 6: Verify Yes selection
print("Yes Selected:", yes_radio.is_selected())

# Step 7: Select Impressive option
impressive_label = driver.find_element(
    By.XPATH, "//label[@for='impressiveRadio']"
)
impressive_label.click()

# Step 8: Verify radio button states
print("Yes Selected After Second Click:", yes_radio.is_selected())
print("Impressive Selected:", impressive_radio.is_selected())

# Step 9: Close browser
time.sleep(2)
driver.quit()
