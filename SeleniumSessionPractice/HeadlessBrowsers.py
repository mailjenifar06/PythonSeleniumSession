from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.support.select import Select
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

#---For Headless mode
options = webdriver.ChromeOptions()
#options.headless = False
options.add_argument("--headless=new")
options.add_argument("--incognito")

driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install(),options=options))
driver.implicitly_wait(5)
driver.get("https://www.reddit.com/")
print(driver.title)
driver.find_element(By.XPATH,'//span[text() = "Log In"]').click()
driver.find_element(By.NAME,'username').send_keys("Jenifar")

time.sleep(3)
driver.quit()

