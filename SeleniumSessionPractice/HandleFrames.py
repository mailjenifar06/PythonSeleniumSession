from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.support.select import Select
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
driver.implicitly_wait(5)
driver.get("https://testautomationcentral.com/demo/frames_iframes.html")
iframe = driver.find_element(By.XPATH, "//iframe[@src='https://www.example.com']")
driver.switch_to.frame(iframe)
frame_ele = driver.find_element(By.XPATH,'//h1[text() = "Example Domain"]')
print(frame_ele.text)
frame_ele2 = driver.find_element(By.XPATH,'//p[contains(., "illustrative examples")]')
print(frame_ele2.text)
driver.switch_to.default_content() # also we can use driver.switch_to.parent_frame()


time.sleep(5)
driver.quit()
