from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.support.select import Select
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
driver.implicitly_wait(5)
driver.get("https://testautomationcentral.com/demo/alerts.html")

#-------ALERT --------
alert = driver.find_element(By.XPATH,'//button[text() = "Alert"]')
alert.click()
show_alert_btn = driver.find_element(By.XPATH,'//button[text() = "Show Alert"]')
show_alert_btn.click()
time.sleep(3)
alert_obj = driver.switch_to.alert # --- To switch to the alert popup
print(alert_obj.text)
alert_obj.accept() # -accept the pop up


#-------Prompt ---

prompt_btn = driver.find_element(By.XPATH,'//button[text() = "Prompt"]')
prompt_btn.click()
time.sleep(2)
show_prompt_btn = driver.find_element(By.CSS_SELECTOR,"button.bg-green-500")
show_prompt_btn.click()
time.sleep(3)
prompt_alert = driver.switch_to.alert
prompt_alert.send_keys("Prompt alert")
print(prompt_alert.text)
prompt_alert.accept()
driver.switch_to.default_content()

time.sleep(5)
driver.quit()