driver.find_element(By.ID, "promtButton").click()

prompt = wait.until(EC.alert_is_present())

print("Prompt Message:", prompt.text)

prompt.send_keys("Armush")

prompt.accept()

response = driver.find_element(By.ID, "promptResult").text

print("Prompt Response:", response)

time.sleep(5)