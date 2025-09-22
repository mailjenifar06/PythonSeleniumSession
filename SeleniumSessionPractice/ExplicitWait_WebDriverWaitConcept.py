from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.support.select import Select
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
driver.get("https://app.hubspot.com/login")

'''Explicit Wait is more flexible and allows you to wait 
for a specific condition to be met before proceeding. 
This is useful for waiting for elements that may take varying amounts of time to load.'''

wait = WebDriverWait(driver, 15)
email = wait.until(EC.presence_of_element_located((By.ID, "username")))
email.send_keys("jen@gmail.com")
time.sleep(2)
driver.quit()


