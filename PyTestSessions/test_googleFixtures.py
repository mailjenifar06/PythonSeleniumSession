import pytest
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService


driver = None
@pytest.fixture(scope="module")
def init_driver():
    global driver
    print("-----setting up driver ---")
    driver = webdriver.Chrome(service = ChromeService(ChromeDriverManager().install()))
    driver.implicitly_wait(5)
    driver.get("https://www.google.com/")

    yield driver
    print("-------teardown ------------")
    driver.quit()

@pytest.mark.usefixtures("init_driver")
def test_title():
    assert driver.title =="Google"
    print(driver.title)

@pytest.mark.usefixtures("init_driver")
def test_url():
    assert driver.current_url == "http://www.google.com"


