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

driver.get("https://swisnl.github.io/jQuery-contextMenu/demo.html")
time.sleep(3)

''' Right click or Context click '''
right_click_btn = driver.find_element(By.XPATH,'//span[text() = "right click me"]')
act_chain = ActionChains(driver)
act_chain.context_click(right_click_btn).perform()
right_click_options = driver.find_elements(By.CSS_SELECTOR, "li.context-menu-icon span")

for r in right_click_options:
    print(r.text)
    if r.text == "Copy":
        r.click()
        break

    time.sleep(1)

time.sleep(3)
driver.quit()

