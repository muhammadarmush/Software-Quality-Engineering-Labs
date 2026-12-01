
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Open Chrome
driver = webdriver.Chrome()

# Set Implicit Wait
driver.implicitly_wait(10)

# Open website
driver.get("https://demoqa.com/dynamic-properties")

# Locate button
button = driver.find_element(By.ID, "enableAfter")

print("Element Located:", button.text)

# Wait until button becomes clickable
wait = WebDriverWait(driver, 10)
button = wait.until(
    EC.element_to_be_clickable((By.ID, "enableAfter"))
)

# Click button
button.click()

print("Button clicked successfully!")

# Wait 5 seconds for screenshot
import time
time.sleep(5)

# Close browser
driver.quit()
