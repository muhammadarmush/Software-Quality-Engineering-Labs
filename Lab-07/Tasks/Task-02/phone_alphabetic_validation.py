from selenium import webdriver
from selenium.webdriver.common.by import By

D = webdriver.Chrome()
try:
    D.get("https://demoqa.com/automation-practice-form")
    phone = D.find_element(By.ID, "userNumber")
    phone.send_keys("abcdefghij")
    print("Stored value:", repr(phone.get_attribute("value")))
    print("Validation message:", phone.get_attribute("validationMessage"))
finally:
    D.quit()

