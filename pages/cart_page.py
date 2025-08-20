import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from base.base_class import Base


class Cart_page(Base):



    def __init__(self, driver_g):
        super().__init__(driver_g)
        self.driver_g = driver_g


    # Locators

    button_registration = "//input[@type='submit']"
    title = "//div[@class='cart-item-title']"
    price = "//*[@id='body']/div[1]/div[3]/div/div/div/form/div/div[1]/div/div/div/div[2]/div/div/div[1]/div/div"


    # Getters

    def get_button_registration(self):
        return WebDriverWait(self.driver_g, 10).until(EC.element_to_be_clickable((By.XPATH, self.button_registration)))

    def get_title(self):
        return WebDriverWait(self.driver_g, 20).until(EC.element_to_be_clickable((By.XPATH, self.title)))

    def get_price(self):
        return WebDriverWait(self.driver_g, 20).until(EC.element_to_be_clickable((By.XPATH, self.price)))



    # Actions

    def click_button_registration(self):
        self.get_button_registration().click()
        print("Click button registration")


    # Methods

    def making_order(self):
        self.get_current_url()
        self.get_assert_word(self.get_title(), "Смартфон Apple iPhone 15 Pro Max 256 ГБ Натуральный Титан (nano SIM+eSIM)")
        self.get_assert_word(self.get_price(), "93 990 ₽")
        self.click_button_registration()
        



