import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from base.base_class import Base


class Final_page(Base):



    def __init__(self, driver_g):
        super().__init__(driver_g)
        self.driver_g = driver_g


    # Locators


    # Getters





    # Actions




    # Methods

    def check(self):
        self.get_current_url()
        self.assert_url("https://upstore24.ru/new_order")
        time.sleep(10)
        self.get_screenshot()


