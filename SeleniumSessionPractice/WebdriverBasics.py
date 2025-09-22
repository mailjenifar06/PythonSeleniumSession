from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()

driver.get("https://www.google.com")
driver.maximize_window()
driver.implicitly_wait(5)
print(driver.title)

driver.find_element(By.NAME, "q").send_keys("Naveen Automation")
opt_list = driver.find_elements(By.XPATH, '//ul[@class="G43f7e"]//li[@role="presentation"]//div[@class="wM6W7d"]/span')
print(len(opt_list))

for opt in opt_list:
    print(opt.text)
    if opt.text == "naveen automationlabs youtube":
        opt.click()
        break

time.sleep(5)

driver.quit()



