from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriver
from selenium.webdriver.chrome.service import Service as ChromeService
import pytest
import time

@pytest.mark.usefixtures("init_driver")
#This will pick the driver method from conftest.py


class BaseTest:
    pass

class TestRediffmail(BaseTest):

    @pytest.mark.parametrize(
        'username,password',
        [
            ("jenifar","jenifar 123"),
            ("sheela","sheela123")

        ]
    )

    def test_login(self,username,password):
        """
        This method is used to test the Rediff login page using parameters
        :param username:
        :param password:
        :return:
        """
        self.driver.get("https://mail.rediff.com/cgi-bin/login.cgi")
        time.sleep(2)
        self.driver.find_element(By.ID,'login1').send_keys(username)
        time.sleep(2)
        self.driver.find_element(By.ID,'password').send_keys(password)
        time.sleep(2)


