from datetime import datetime
from pathlib import Path
from selenium import webdriver

D = webdriver.Chrome()
try:
    D.get("https://www.selenium.dev")
    assert "Incorrect expected title" in D.title
except Exception:
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    path = Path(__file__).with_name(f"failure-{stamp}.png")
    D.save_screenshot(str(path))
    print("Failure screenshot:", path)
    raise
finally:
    D.quit()

