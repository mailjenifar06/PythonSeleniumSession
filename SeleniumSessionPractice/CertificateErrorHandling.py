from selenium import webdriver
from selenium.webdriver import Keys, DesiredCapabilities
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


options = Options()
options.accept_insecure_certs = True
'''One way of handling certificate errors'''

options.add_argument("--ignore-certificate-errors")
options.add_argument("--allow-running-insecure-content")
options.add_argument("--disable-web-security")
options.add_argument("--disable-gpu")  # sometimes helps
options.add_argument("--test-type")
options.add_argument("--disable-features=CertificateTransparency")

driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install(),options = options))
driver.implicitly_wait(10)

'''
desired_capabilities = DesiredCapabilities().CHROME.copy()
desired_capabilities['acceptInsecureCerts'] = True
'''
driver.get("https://expired.badssl.com/")
time.sleep(2)
print(driver.find_element(By.TAG_NAME,'h1').text)

time.sleep(2)
driver.quit()

