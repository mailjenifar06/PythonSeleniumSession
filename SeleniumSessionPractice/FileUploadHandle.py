from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.support.select import Select
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
driver.implicitly_wait(5)
driver.get("https://testautomationcentral.com/demo/file_upload.html")

#type = file should be there in the HTML DOM to perform file upload

driver.find_element(By.ID,"file-input").send_keys("C:\\Users\\manoj\\Desktop\\Fio Thumbprint1.jpg")
driver.find_element(By.XPATH,'//button[@type = "button"]').click()

time.sleep(2)
driver.quit()
