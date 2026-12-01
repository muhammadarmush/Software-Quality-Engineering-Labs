
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

# Step 1: Open Chrome browser
driver = webdriver.Chrome()

# Step 2: Open dropdown practice website
driver.get("https://the-internet.herokuapp.com/dropdown")

# Step 3: Maximize browser
driver.maximize_window()

time.sleep(2)

# Step 4: Locate dropdown
dropdown_element = driver.find_element(By.ID, "dropdown")

# Step 5: Create Select object
dropdown = Select(dropdown_element)

# Step 6: Select by visible text
dropdown.select_by_visible_text("Option 1")
print("Selected by Text:", dropdown.first_selected_option.text)

# Step 7: Select by index
dropdown.select_by_index(2)
print("Selected by Index:", dropdown.first_selected_option.text)

# Step 8: Select by value
dropdown.select_by_value("1")
print("Selected by Value:", dropdown.first_selected_option.text)

# Step 9: Close browser
time.sleep(2)
driver.quit()
