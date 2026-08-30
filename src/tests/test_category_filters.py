
import allure
import pytest

from pages.home_page import HomePage

FILTER_CASES = [
    pytest.param("attribute", 157, "/oppo-a6x-4gb-ram-64gb-rom-best-price",
                 "Internal Storage", id="storage-157-oppo-a6x"),
    pytest.param("attribute", 158, "/oneplus-nord-ce4-lite-5g-8256gb-best-price",
                 "Internal Storage", id="storage-158-oneplus-nord-ce4-lite"),
    pytest.param("attribute", 159, "/samsung-galaxy-tab-a11-lte-464-gb",
                 "Internal Storage", id="storage-159-galaxy-tab-a11"),
    pytest.param("attribute", 150, "/samsung-galaxy-tab-a11-lte-464-gb",
                 "RAM", id="ram-150-galaxy-tab-a11"),
    pytest.param("attribute", 151, "/oneplus-nord-ce4-lite-5g-8256gb-best-price",
                 "RAM", id="ram-151-oneplus-nord-ce4-lite"),
    pytest.param("brand", 7418, "/samsung-galaxy-5g-m06-6gb-128gb",
                 "Brand", id="brand-7418-galaxy-m06"),
    pytest.param("brand", 324, "/xiaomi-17t-5g-12gb-256gb",
                 "Brand", id="brand-324-xiaomi-17t"),
]


@allure.feature("Category Filters")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.parametrize("filter_type,filter_id,expected_href,group", FILTER_CASES)
def test_filter_shows_expected_product(driver, base_url, filter_type, filter_id, expected_href, group):
    
    allure.dynamic.title(f"{group} filter {filter_id} shows the expected product")

    home = HomePage(driver)
    home.open(base_url)
    category = home.go_to_smartphone_category()

    if filter_type == "attribute":
        category.check_attribute_filter(filter_id)
    else:
        category.check_brand_filter(filter_id)

    assert category.is_product_visible(expected_href), (
        f"Expected product at {expected_href} to appear after checking "
        f"{group} filter id {filter_id}, but it wasn't found."
    )
