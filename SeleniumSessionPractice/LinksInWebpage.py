from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome(service = ChromeService(ChromeDriverManager().install()))
driver.implicitly_wait(5)
driver.get("https://www.freshworks.com/")
print(driver.title)

#Find total number of links in web page
total_links = driver.find_elements(By.TAG_NAME, "a")
print(len(total_links))

for link in total_links:
    # Prints the hyperlinks
    print(link.get_attribute("href"))
    # Prints the link text
    print(link.text)

#Find total number of image sin web page
image_list = driver.find_elements(By.TAG_NAME, "img")
print(len(image_list))

for img in image_list:
    print(img.get_attribute("src")) # Prints the hyperlinks
time.sleep(5)
driver.quit()