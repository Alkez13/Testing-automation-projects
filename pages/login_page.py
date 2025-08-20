import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from base.base_class import Base


class Login_page(Base):

    def __init__(self, driver_g):
        super().__init__(driver_g)
        self.driver_g = driver_g

    url = "https://upstore24.ru/client_account/login"


    # Locators

    user_name = "//input[@id='email']"
    password = "//input[@id='password']"
    login_button = "//button[@name='commit']"
    main_word = "//div[@class='co-section--checkout_header co-checkout-block--padded']"
    heading = "//a[@href='https://upstore24.ru']"


    # Getters

    def get_user_name(self):
        return WebDriverWait(self.driver_g, 10).until(EC.element_to_be_clickable((By.XPATH, self.user_name)))

    def get_password(self):
        return WebDriverWait(self.driver_g, 10).until(EC.element_to_be_clickable((By.XPATH, self.password)))

    def get_login_button(self):
        return WebDriverWait(self.driver_g, 10).until(EC.element_to_be_clickable((By.XPATH, self.login_button)))

    def get_main_word(self):
        return WebDriverWait(self.driver_g, 10).until(EC.element_to_be_clickable((By.XPATH, self.main_word)))

    def get_heading(self):
        return WebDriverWait(self.driver_g, 10).until(EC.element_to_be_clickable((By.XPATH, self.heading)))

    # Actions

    def input_user_name(self, user_name):
        self.get_user_name().send_keys(user_name)
        print("Input user name")

    def input_password(self, password):
        self.get_password().send_keys(password)
        print("Input password")

    def click_login_button(self):
        self.get_login_button().click()
        print("Click login_button")

    def click_heading(self):
        self.get_heading().click()
        print("Click heading")


    # Methods

    def authorization(self, login_name, login_password):
        self.driver_g.get(self.url)
        self.driver_g.maximize_window()
        self.input_user_name("my_login@mail.ru")
        self.input_password("Ivan2131564")
        self.click_login_button()
        self.get_current_url()
        self.get_assert_word(self.get_main_word(), "История заказов")
        self.click_heading()

