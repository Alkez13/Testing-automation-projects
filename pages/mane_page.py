import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from base.base_class import Base


class Main_page(Base):



    def __init__(self, driver_g):
        super().__init__(driver_g)
        self.driver_g = driver_g


    # Locators
    iphone = "//span[@class='banners-item-title']"
    check_word = "//h1[@class='section-title']"

    # Getters

    def get_iphone(self):
        return WebDriverWait(self.driver_g, 10).until(EC.element_to_be_clickable((By.XPATH, self.iphone)))

    def get_check_word(self):
        return WebDriverWait(self.driver_g, 10).until(EC.element_to_be_clickable((By.XPATH, self.check_word)))

    # Actions

    def click_iphone(self):
        self.get_iphone().click()
        print("Click iphone")


    # Methods

    def going_catalog(self):
        self.get_current_url()
        self.click_iphone()
        self.get_assert_word(self.get_check_word(), "Смартфоны Apple iPhone")


