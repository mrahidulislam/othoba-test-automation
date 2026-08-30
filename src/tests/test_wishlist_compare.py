
import allure

from pages.home_page import HomePage


@allure.feature("Wishlist")
@allure.title("Wishlist link does not lead anywhere new - redirects back to the homepage")
@allure.severity(allure.severity_level.MINOR)
def test_wishlist_link_redirects_to_homepage(driver, base_url):
    home = HomePage(driver)
    home.open(base_url)

    home.click_wishlist()

    assert home.current_url.rstrip("/") == base_url.rstrip("/"), (

    )


@allure.feature("Compare")
@allure.title("Compare page shows no products - no discoverable way to add one")
@allure.severity(allure.severity_level.MINOR)
def test_compare_page_shows_no_products(driver, base_url):
    home = HomePage(driver)
    home.open(base_url)

    home.click_compare()

    assert home.compare_shows_no_products(), (

    )
