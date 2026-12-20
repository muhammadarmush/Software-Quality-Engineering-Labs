from selenium import webdriver
from selenium.webdriver.common.by import By

D = webdriver.Chrome()
try:
    D.get("https://demoqa.com/automation-practice-form")
    D.find_element(By.ID, "submit").click()
    first = D.find_element(By.ID, "firstName")
    print("Validation state:", first.get_attribute("class"))
    print("Message:", first.get_attribute("validationMessage"))
finally:
    D.quit()

