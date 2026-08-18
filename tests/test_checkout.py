import allure

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


@allure.title("SauceDemo checkout: two products")
def test_checkout_two_products(driver):
    LoginPage(driver).open().login()
    inventory = InventoryPage(driver)
    inventory.add_two_products()
    inventory.open_cart()

    cart = CartPage(driver)
    assert cart.item_count() == 2
    cart.checkout()

    checkout = CheckoutPage(driver)
    checkout.fill_customer()
    assert checkout.total().startswith("Total:")
    assert "Thank you for your order" in checkout.finish()


@allure.title("Intentional failure used for CI screenshot verification")
def test_failure_screenshot(driver):
    driver.get("https://www.saucedemo.com/")
    assert False, "Intentional failure: screenshot hook must capture this page"
