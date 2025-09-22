from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time

# Set up headless Chrome
options = webdriver.ChromeOptions()
options.headless = True
options.add_argument("--window-size=1920,1080")  # Start with a large window

driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()), options=options)
driver.implicitly_wait(10)

# Open Reddit
driver.get("https://www.reddit.com/")

#-- To capture the screenshot
driver.get_screenshot_as_file("Reddit_hompage.png")

# Wait until body is present to ensure the page has loaded
WebDriverWait(driver, 15).until(EC.presence_of_element_located((By.TAG_NAME, "body")))

# Resize window to full page height and width
width = driver.execute_script("return document.body.scrollWidth")
height = driver.execute_script("return document.body.scrollHeight")
driver.set_window_size(width, height)

# Take full-page screenshot
driver.find_element(By.TAG_NAME, "body").screenshot("Reddit Full HomePage.png")

driver.quit()