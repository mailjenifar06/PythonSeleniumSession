from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.support.select import Select
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
driver.implicitly_wait(5)
driver.get("https://www.tutorialspoint.com/selenium/practice/selenium_automation_practice.php")
driver.maximize_window()
print(driver.title)
subject = driver.find_element(By.ID, "subjects")
driver.execute_script("arguments[0].scrollIntoView();",subject)

'''
#Select a value from dropdown without Select class - use driver.find_elements()

state_list = driver.find_elements(By.XPATH, '//select[@id = "state"]/option')
print(len(state_list))

for s in state_list:
    print(s.text)
    if s.text == "Rajasthan":
        s.click()
        break
'''

#Create a generic method to select from dropdown without using Select class

def select_values_dropdown(Dropdown_list, value):
    print(len(Dropdown_list))
    for s in Dropdown_list:
        print(s.text)
        if s.text == value:
            s.click()
            break
state_list = driver.find_elements(By.XPATH, '//select[@id = "state"]/option')
select_values_dropdown(state_list, "Rajasthan")
select_values_dropdown(state_list, "Haryana")

city_list = driver.find_elements(By.XPATH, '//select[@id = "city"]/option')
select_values_dropdown(city_list, "Lucknow")





time.sleep(3)
driver.quit()
