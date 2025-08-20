import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from base.base_class import Base


class Catalog_page(Base):



    def __init__(self, driver_g):
        super().__init__(driver_g)
        self.driver_g = driver_g



    # Locators
    filter_slider = "//span[@class='irs-slider from']"
    filter_1 = "//label[@for='filter-value-109849128']"
    button_choice = "//*[@id='insales-section-collection']/div/div/div[1]/div/form/div[3]/div[1]/button"
    cart = "//a[@class='button button--primary button--block button--large']"

    # Getters

    def get_filter_slider(self):
        return WebDriverWait(self.driver_g, 10).until(EC.element_to_be_clickable((By.XPATH, self.filter_slider)))

    def get_filter_1(self):
        return WebDriverWait(self.driver_g, 10).until(EC.element_to_be_clickable((By.XPATH, self.filter_1)))

    def get_button_choice(self):
        return WebDriverWait(self.driver_g, 10).until(EC.element_to_be_clickable((By.XPATH, self.button_choice)))

    def get_cart(self):
        return WebDriverWait(self.driver_g, 10).until(EC.element_to_be_clickable((By.XPATH, self.cart)))

    # Actions

    def click_filter_slider(self):
        actions = ActionChains(self.driver_g)
        actions.click_and_hold(self.get_filter_slider()).move_by_offset(+50, 0).release().perform()
        print("Click filter slider")

    def click_filter_1(self):
        self.get_filter_1().click()
        print("Click filter_1")

    def click_button_choice(self):
        self.get_button_choice().click()
        print("Click button choice")

    def click_cart(self):
        self.get_cart().click()
        print("Click cart")


    # Methods

    def selection_product(self):
        self.get_current_url()
        self.click_filter_slider()
        self.click_filter_1()
        self.click_button_choice()
        self.click_cart()



