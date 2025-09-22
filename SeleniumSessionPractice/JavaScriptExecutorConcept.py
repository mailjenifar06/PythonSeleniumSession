from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.support.select import Select
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
driver.get("https://www.tutorialspoint.com/selenium/practice/selenium_automation_practice.php")

gender = driver.find_element(By.ID, "gender")
driver.execute_script("arguments[0].click();",gender)
email = driver.find_element(By.ID, "email")
#email.send_keys("jen@gmail.com")
#Another way To enter a value in the text field
driver.execute_script("document.getElementByID('email').value = 'jen.gmail.com';")

#To get the page title using Java script
title = driver.execute_script("return document.title;")
print(title)

#Refresh the page using Java script
driver.execute_script("history.go(0);")

#Generate an alert
driver.execute_script('alert("Hello Selenium");')

#Get the inner text from a page
inner_text = driver.execute_script("return document.documentElement.innerText;")
print(inner_text)

#Highlight an element
driver.execute_script('arguments[0].style.border = "3px solid blue"', email)

#Scroll a page down till the end
driver.execute_script("window.scrollTo(0,document.body.scrollHeight);")

#Scroll a page up
driver.execute_script("window.scrollTo(document.body.scrollHeight,0);")

#Scroll a page down until web element is found
state = driver.find_element(By.ID, "state")
driver.execute_script("arguments[0].scrollIntoView(true);",state )


#Get the user agent like browser info
print(driver.execute_script("return navigator.userAgent;"))

time.sleep(3)
driver.quit()
