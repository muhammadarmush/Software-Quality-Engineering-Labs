from pathlib import Path
from selenium import webdriver

OUT = Path(__file__).with_name("screenshots"); OUT.mkdir(exist_ok=True)
D = webdriver.Chrome()
try:
    for name, url in {"google":"https://google.com", "wikipedia":"https://wikipedia.org", "python":"https://python.org"}.items():
        D.get(url); D.save_screenshot(str(OUT / f"{name}.png"))
finally:
    D.quit()

