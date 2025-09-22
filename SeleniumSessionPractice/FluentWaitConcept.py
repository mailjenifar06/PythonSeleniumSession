from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.support.ui import FluentWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://example.com")

'''Fluent Wait
 is an extension of Explicit Wait and allows you to define the frequency 
with which the WebDriver should check for the condition. 
It also allows you to ignore specific exceptions while waiting.'''

wait = FluentWait(driver)
wait.withTimeout(5000)
wait.pollingEvery(250)
wait.ignoring(NoSuchElementException)

element = wait.until(EC.presence_of_element_located((By.ID, "myDynamicElement")))