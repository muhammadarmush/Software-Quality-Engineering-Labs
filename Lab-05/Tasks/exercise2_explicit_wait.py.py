
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Open Chrome browser
driver = webdriver.Chrome()

# Open website
driver.get("https://demoqa.com/dynamic-properties")

# Create Explicit Wait
wait = WebDriverWait(driver, 10)

# Wait until button becomes clickable
print("Waiting for button to become clickable...")

button = wait.until(
    EC.element_to_be_clickable((By.ID, "enableAfter"))
)

print("Button is now clickable!")

# Click button
button.click()

print("Button clicked successfully!")

# Wait until color change button becomes visible
color_button = wait.until(
    EC.visibility_of_element_located((By.ID, "colorChange"))
)

print("Color Change Button is visible!")

# Wait 5 seconds for screenshot
time.sleep(5)

# Close browser
driver.quit()
