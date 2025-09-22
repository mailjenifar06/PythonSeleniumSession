from selenium import webdriver
from webdriver_manager.chrome import ChromeDriver, ChromeDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.by import By
import time

driver=webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
driver.implicitly_wait(10)
driver.get("https://www.jqueryscript.net/demo/Drop-Down-Combo-Tree/")
driver.maximize_window()
time.sleep(3)
'''
#---Generic method to select a checkbox  in a multiselect dropdown

def select_options(options_list, value):
    for c in choice_list:
        print(c.text)
        if c.text == value:
            c.click()
            break

driver.find_element(By.ID, "justAnInputBox").click()
time.sleep (2)

#collect the list of choices

choice_list = driver.find_elements(By.CSS_SELECTOR,"span.comboTreeItemTitle")
select_options(choice_list,'choice 2')

'''
'''
for c in choice_list:
    print(c.text)
    if c.text == "choice 2 1":
        c.click()
        break
'''
'''
#----Generic method to select multiple checkboxes from the dropdown

driver.find_element(By.ID, "justAnInputBox").click()
time.sleep (2)
choice_list = driver.find_elements(By.CSS_SELECTOR,"span.comboTreeItemTitle")
value_list = ['choice 1', 'choice 2']
value_list = ['choice 2']

def select_multivalues(options_list, values):
    for c in choice_list:
        print(c.text)
        for v in range(len(values)):
            if c.text ==values[v]:
                c.click()
                break
select_multivalues(choice_list,value_list)
'''

#--------Generic method to select all the checkboxes in the dropdown
driver.find_element(By.ID, "justAnInputBox").click()
time.sleep (2)
choice_list = driver.find_elements(By.CSS_SELECTOR,"span.comboTreeItemTitle")
value_list = ['all']

def select_all_values(options_list, values):
    if not values[0] =='all':
        for c in choice_list:
            print(c.text)
            for v in range(len(values)):
                if c.text ==values[v]:
                    c.click()
                    break

    else:
        try:
            for c in options_list:
                c.click()
        except Exception as e:
            print(e)

select_all_values(choice_list,value_list)
time.sleep(5)
driver.quit()



