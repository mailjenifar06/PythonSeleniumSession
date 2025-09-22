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

#-----Create customer method to select more than one dropdown---

def select_dropdown(element, value):
    select = Select(element)
    select.select_by_visible_text(value)

state_dropdown = driver.find_element(By.ID,"state")
city_dropdown = driver.find_element(By.ID, "city")
select_dropdown(state_dropdown, "Rajasthan")
select_dropdown(city_dropdown, "Agra")

#----Print all the values from state dropdown using Select class (use .options )

state = Select(state_dropdown)
state_list = state.options

for s in state_list:
    print(s.text)
    if s.text == "Haryana":
        s.click()
        break


#state = Select(state_dropdown)
#state.select_by_visible_text("NCR") # Selects the state as NCR from dropdown
#state.select_by_index(2) # selects Uttar Pradesh from dropdown. Index starts from 0
#state.select_by_value("Rajasthan") # Selects Rajasthan from state dropdown

# To identify if the dropdown is multi select or not. Returns None if it is not
#print(state.is_multiple)

#De-selection - is used to deselect the dropdown




time.sleep(5)
driver.quit()
