from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.support.select import Select
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
driver.implicitly_wait(5)
driver.get("https://www.reddit.com/")

#--Add cookie
driver.add_cookie(
    {'name': 'Jenifar',
     'value': '3',
     'domain': 'reddit.com'})

#Get the cookies list
cookies = driver.get_cookies()
print(len(cookies))

for c in cookies:
    print(c)

#--- print(driver.get_cookies())  also prints the cookies in dictionary format

time.sleep(3)
driver.quit()