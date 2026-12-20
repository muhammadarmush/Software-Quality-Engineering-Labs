from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By

D = webdriver.Chrome()
try:
    D.get("https://www.python.org")
    header = D.find_element(By.ID, "top")
    header.screenshot(str(Path(__file__).with_name("header.png")))
finally:
    D.quit()

