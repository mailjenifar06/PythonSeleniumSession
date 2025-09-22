from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.firefox.service import Service as FirefoxService
import time

browser_name = 'chrome'

if browser_name == 'chrome':

    driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))

elif browser_name == 'firefox':
    driver = webdriver.Firefox(service=FirefoxService(GeckoDriverManager().install()))

else:
    print("Please enter correct browser name")
    raise Exception ("Driver not found")

driver.implicitly_wait(5)
driver.get("https://google.com")
print(driver.title)
time.sleep(3)
driver.quit()
