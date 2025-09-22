from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome(service = ChromeService(ChromeDriverManager().install()))
driver.implicitly_wait(5)
driver.get("https://www.tutorialspoint.com/selenium/practice/selenium_automation_practice.php")
print(driver.title)

#Identifying locators for input field

name = driver.find_element(By.ID,"name")
email = driver.find_element(By.ID,"email")
gender = driver.find_element(By.ID,"gender")
mobile_num = driver.find_element(By.ID,"mobile")
subject = driver.find_element(By.ID,"subjects")
name.send_keys("Jenifar")
email.send_keys("jenifar@gmail.com")
gender.click()
mobile_num.send_keys("9003245567")
subject.send_keys("Science")



time.sleep(5)
driver.quit()


