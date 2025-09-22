from openpyxl import load_workbook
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
driver.execute_script("window.scrollTo(0,document.body.scrollHeight);")


#Open the work book
wb = load_workbook("Registration.xlsx")
sheet = wb["reg"]

#Get Total # of Rows
row_count = sheet.max_row
col_count = sheet.max_column
print("Total Rows: ", row_count)
print("Total columns: ",col_count)

# Read the data from the sheet (assuming first row is header)

for curr_row in range(2, row_count + 1):  # start at 2 if row 1 is headers
    name_cell = sheet.cell(curr_row,1).value
    email_cell = sheet.cell(curr_row, 2).value
    gender_cell = sheet.cell(curr_row, 3).value
    mobile_cell = sheet.cell(curr_row, 4).value
    dob_cell = sheet.cell(curr_row, 5).value
    subject_cell = sheet.cell(curr_row, 6).value
    state_cell = sheet.cell(curr_row, 7).value
    city_cell = sheet.cell(curr_row, 8).value

    name = driver.find_element(By.ID, "name")
    email = driver.find_element(By.ID, "email")
    gender = driver.find_element(By.ID, "gender")
    mobile = driver.find_element(By.ID, "mobile")
    DOB = driver.find_element(By.ID, "dob")
    subject = driver.find_element(By.ID, "subjects")




    name.clear()
    name.send_keys(name_cell)
    email.clear()
    email.send_keys(email_cell)
    #gender.clear()
    #gender.send_keys(gender_cell)
    mobile.clear()
    mobile.send_keys(mobile_cell)
    DOB.clear()
    DOB.send_keys(dob_cell)
    subject.clear()
    subject.send_keys(subject_cell)

#Custom dropdown for state
    state = driver.find_element(By.ID, "state")
    state.click()
    time.sleep(1)
    state.send_keys(state_cell)
    state.send_keys(Keys.ENTER)

#Custom dropdown for city
    city = driver.find_element(By.ID, "city")
    city.click()
    time.sleep(1)
    city.send_keys(city_cell)
    city.send_keys(Keys.ENTER)



    time.sleep(5)
driver.quit()


