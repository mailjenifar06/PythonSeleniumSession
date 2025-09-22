from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
import time


driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
driver.implicitly_wait(5)
driver.maximize_window()
driver.get("https://www.spicejet.com/")
time.sleep(3)

'''Move to element'''
travel_policy = driver.find_element(By.XPATH, '//div[text() = "Travel Policies"]')
act_chain = ActionChains(driver)
act_chain.move_to_element(travel_policy).perform()
psngr_support = driver.find_element(By.XPATH, '//div[text() = "Passenger Support"]')
psngr_support.click()


time.sleep(3)
driver.quit()
