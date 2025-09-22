from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.support.select import Select
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
'''Implicitly Wait - used only for the web elements on a web page to be loaded. 
Cannot be applied for title, alerts, URL etc..
Implicit Wait tells the WebDriver to wait for a certain amount of time 
before throwing an exception if it cannot find an element. 
This wait is applied globally to the WebDriver instance 
and is useful when you know the maximum time an element might take to appear.
It is dynamic/global wait and will be applied only for all web elements on a page'''

driver.implicitly_wait(5)
driver.get("https://app.hubspot.com/login")
user_name = driver.find_element(By.ID, "username")
user_name.send_keys("jenifar@gmail.com")


