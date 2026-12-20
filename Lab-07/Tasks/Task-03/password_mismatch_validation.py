from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By

page = Path(__file__).with_name("password_form.html").resolve().as_uri()
D = webdriver.Chrome()
try:
    D.get(page)
    D.find_element(By.ID, "password").send_keys("Secret123")
    confirm = D.find_element(By.ID, "confirm")
    confirm.send_keys("Different123")
    D.find_element(By.ID, "submit").click()
    print("Validation message:", confirm.get_attribute("validationMessage"))
finally:
    D.quit()

