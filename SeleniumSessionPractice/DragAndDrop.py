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

driver.get("https://jqueryui.com/droppable/")

iframe = driver.find_element(By.CSS_SELECTOR, "iframe.demo-frame")
driver.switch_to.frame(iframe)

src = driver.find_element(By.XPATH, '//div[@id = "draggable"]')
target = driver.find_element(By.XPATH, '//div[@id = "droppable"]')
act_chain = ActionChains(driver)

#--- To drag and drop an element
#act_chain.drag_and_drop(src,target).perform()

#--another way to drag and drop
act_chain.click_and_hold(src).move_to_element(target).release().perform()


time.sleep(3)
driver.switch_to.default_content()
driver.quit()

