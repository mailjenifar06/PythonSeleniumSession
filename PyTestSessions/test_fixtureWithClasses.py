import pytest
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.firefox.service import Service as FirefoxService

@pytest.fixture(scope = 'class')
def init_chrome_driver(request):
    ch_driver = webdriver.Chrome(service = ChromeService(ChromeDriverManager().install()))
    request.cls.driver = ch_driver
    yield
    ch_driver.close()

@pytest.fixture(scope = 'class')
def init_firefox_driver(request):
    ff_driver = webdriver.Firefox(service = FirefoxService(GeckoDriverManager().install()))
    request.cls.driver = ff_driver
    yield
    ff_driver.close()

#Create a base class with fixtures
@pytest.mark.usefixtures('init_chrome_driver')
class Base_Chrome_Test():
    pass

class Test_Google_Chrome(Base_Chrome_Test):

    def test_google_chrome_title(self):
        self.driver.get("https://www.google.com")
        assert self.driver.title == "Google"

@pytest.mark.usefixtures("init_firefox_driver")
class Base_Firefox_test():
    pass

class Test_Firefox_test(Base_Firefox_test):
    def test_firefox_title(self):
        self.driver.get("https://www.google.com")
        assert self.driver.title == "Google"
