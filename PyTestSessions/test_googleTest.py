import pytest
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService

driver = None

@pytest.fixture(scope="module")
def init_driver():
    global driver
    print(" ------- Setting and initializing the driver ----------")
    driver = webdriver.Chrome(service = ChromeService(ChromeDriverManager().install()))
    driver.implicitly_wait(10)
    driver.get("https://www.google.com/")

    yield driver
    driver.quit()
#we can also use @pytest.mark.usefixtures(init_driver)
def test_title(init_driver): #And we can write as def test_title()
    assert driver.title == "Google"

#we can also use @pytest.mark.usefixtures(init_driver)
def test_url(init_driver):
    assert driver.current_url == ("https://www.google.com/?gws_rd=ssl")
