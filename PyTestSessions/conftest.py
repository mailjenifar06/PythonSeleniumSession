from selenium import webdriver
from webdriver_manager.chrome import ChromeDriver, ChromeDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.firefox.service import Service as FirefoxService
import pytest

@pytest.fixture(params = ['chrome', 'firefox'],scope='class')

def init_driver(request):
    if request.param =='chrome':
        driver =webdriver.Chrome(service = ChromeService(ChromeDriverManager().install()))
    if request.param =='firefox':
        driver = webdriver.Firefox(service = FirefoxService(executable_path=GeckoDriverManager().install()))
    request.cls.driver = driver
    driver.implicitly_wait(10)
    driver.maximize_window()
    yield driver
    driver.quit()

