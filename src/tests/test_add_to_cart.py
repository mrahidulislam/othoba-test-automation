import os

import allure
from dotenv import load_dotenv

from pages.home_page import HomePage


load_dotenv()

TEST_PHONE = os.getenv("OTHOBA_TEST_PHONE")
TEST_PASSWORD = os.getenv("OTHOBA_TEST_PASSWORD")


@allure.feature("Add to Cart")
@allure.title("Add the first available smartphone to cart")
@allure.severity(allure.severity_level.CRITICAL)
def test_add_smartphone_to_cart(driver, base_url):

    assert TEST_PHONE and TEST_PASSWORD, (
        "OTHOBA_TEST_PHONE / OTHOBA_TEST_PASSWORD are not set - "
        "check the .env file"
    )

    home = HomePage(driver)
    home.open(base_url)

    category = home.go_to_smartphone_category()

    product = category.open_first_product()

    product.select_first_available_color()

    cart = product.add_to_cart(
        TEST_PHONE,
        TEST_PASSWORD
    )

    assert cart.is_cart_loaded(), (
        "Cart page did not load or the product was not present in the cart."
    )