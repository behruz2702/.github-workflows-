from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CheckoutPage:
    FIRST = (By.ID, "first-name")
    LAST = (By.ID, "last-name")
    ZIP = (By.ID, "postal-code")
    CONTINUE = (By.ID, "continue")
    FINISH = (By.ID, "finish")
    TOTAL = (By.CLASS_NAME, "summary_total_label")
    COMPLETE = (By.CLASS_NAME, "complete-header")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def fill_customer(self, first="Behruz", last="Test", zip_code="735700"):
        self.wait.until(EC.visibility_of_element_located(self.FIRST)).send_keys(first)
        self.driver.find_element(*self.LAST).send_keys(last)
        self.driver.find_element(*self.ZIP).send_keys(zip_code)
        self.driver.find_element(*self.CONTINUE).click()

    def total(self):
        return self.wait.until(EC.visibility_of_element_located(self.TOTAL)).text

    def finish(self):
        self.wait.until(EC.element_to_be_clickable(self.FINISH)).click()
        return self.wait.until(EC.visibility_of_element_located(self.COMPLETE)).text
