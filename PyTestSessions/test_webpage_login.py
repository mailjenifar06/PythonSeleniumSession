from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.support.select import Select
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.by import By
import time

def test_google():
    driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
    driver.implicitly_wait(5)
    driver.get("https://www.google.com/")
    assert (driver.title == "Google")
    driver.quit()

def test_facebook():
    driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
    driver.implicitly_wait(5)
    driver.get("https://www.facebook.com/")
    assert (driver.title == "Facebook - log in or sign up")
    driver.quit()

def test_rediffmail():
    driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
    driver.implicitly_wait(5)
    driver.get("https://mail.rediff.com/cgi-bin/login.cgi")
    assert (driver.title == "Rediff mail")
    driver.quit()

