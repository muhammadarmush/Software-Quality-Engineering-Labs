
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Open Chrome
driver = webdriver.Chrome()

# Open website
driver.get("https://demoqa.com/dynamic-properties")

# Exercise 1: Implicit Wait
print("Testing Implicit Wait...")

driver.implicitly_wait(10)

start_time = time.time()

element1 = driver.find_element(By.ID, "enableAfter")

implicit_time = time.time() - start_time

print("Implicit Wait Element Located:", element1.text)
print("Implicit Wait Time:", round(implicit_time, 2), "seconds")


# Exercise 2: Explicit Wait
print("\nTesting Explicit Wait...")

start_time = time.time()

element2 = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.ID, "enableAfter"))
)

explicit_time = time.time() - start_time

print("Explicit Wait Element Clickable:", element2.text)
print("Explicit Wait Time:", round(explicit_time, 2), "seconds")


# Comparison
print("\n----- WAIT COMPARISON -----")
print("Implicit Wait:", round(implicit_time, 2), "seconds")
print("Explicit Wait:", round(explicit_time, 2), "seconds")

# Wait for screenshot
time.sleep(5)

driver.quit()
