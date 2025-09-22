from openpyxl import load_workbook
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome(service= ChromeService(ChromeDriverManager().install()))
driver.implicitly_wait(10)
driver.get("https://www.tutorialspoint.com/selenium/practice/webtables.php")
Add_btn = driver.find_element(By.XPATH,'//button[text() = "Add"]')
Add_btn.click()
time.sleep(1)

wb = load_workbook("Add Data to table.xlsx")
sheet = wb["Add to table"]

row_count = sheet.max_row
column_count = sheet.max_column

print(row_count)
print(column_count)

for curr_row in range(2, row_count + 1):
    first_name = sheet.cell(curr_row, 1).value
    last_name = sheet.cell(curr_row,2).value
    email = sheet.cell(curr_row,3).value
    age =  sheet.cell(curr_row,4).value
    salary =sheet.cell(curr_row,5).value
    dept = sheet.cell(curr_row,6).value

    f_name = driver.find_element(By.ID, 'firstname')
    l_name = driver.find_element(By.ID, 'lastname')
    email_ele = driver.find_element(By.ID, 'email')
    age_ele = driver.find_element(By.ID, 'age')
    salary_ele = driver.find_element(By.ID, 'salary')
    department_ele = driver.find_element(By.ID, 'deparment')


    f_name.clear()
    f_name.send_keys(str(first_name))
    l_name.clear()
    l_name.send_keys(str(last_name))
    email_ele.clear()
    email_ele.send_keys(str(email))
    age_ele.clear()
    age_ele.send_keys(str(age))
    salary_ele.clear()
    salary_ele.send_keys(str(salary))
    department_ele.clear()
    department_ele.send_keys(str(dept))



    time.sleep(2)


driver.quit()




