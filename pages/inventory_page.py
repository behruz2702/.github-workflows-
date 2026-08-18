from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class InventoryPage:
    ADD_BACKPACK = (By.ID, "add-to-cart-sauce-labs-backpack")
    ADD_BIKE = (By.ID, "add-to-cart-sauce-labs-bike-light")
    CART = (By.CLASS_NAME, "shopping_cart_link")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def add_two_products(self):
        self.wait.until(EC.element_to_be_clickable(self.ADD_BACKPACK)).click()
        self.wait.until(EC.element_to_be_clickable(self.ADD_BIKE)).click()

    def open_cart(self):
        self.wait.until(EC.element_to_be_clickable(self.CART)).click()
