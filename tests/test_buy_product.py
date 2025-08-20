
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.wait import WebDriverWait

from pages.cart_page import Cart_page
from pages.catalog_page import Catalog_page
from pages.final_page import Final_page
from pages.login_page import Login_page
from pages.mane_page import Main_page


def test_select_product():
    options = webdriver.ChromeOptions()
    options.add_argument("--guest")
    options.add_experimental_option("detach", True)
    g = Service('C:\\Users\\New Era\\PycharmProjects\\resource\\chromedriver.exe')
    driver_g = webdriver.Chrome(options=options, service=g)

    login = Login_page(driver_g)
    login.authorization("my_login@mail.ru", "Ivan2131564")

    mp = Main_page(driver_g)
    mp.going_catalog()

    ctp = Catalog_page(driver_g)
    ctp.selection_product()

    cp = Cart_page(driver_g)
    cp.making_order()

    fp = Final_page(driver_g)
    fp.check()
