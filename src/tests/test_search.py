import allure

from pages.home_page import HomePage

@allure.feature("Search & Search Results")
@allure.title("Search returns results for a valid keyword")
@allure.severity(allure.severity_level.CRITICAL)
def test_search_returns_results(driver, base_url):
    home = HomePage(driver)
    home.open(base_url)
    results = home.search("Kids")

    assert "kids" in results.get_heading_text().lower()
    assert results.get_result_count() > 0

@allure.feature("Search & Search Results")
@allure.title("Search returns zero results for a nonsense keyword")
@allure.severity(allure.severity_level.NORMAL)
def test_search_no_results_for_nonsense_term(driver, base_url):
    home = HomePage(driver)
    home.open(base_url)
    results = home.search("zzzznonexistentproductzzzz123")

    assert results.get_result_count() == 0

@allure.feature("Search & Search Results")
@allure.title("Sort By dropdown registers the selected option")
@allure.severity(allure.severity_level.NORMAL)
def test_sort_by_changes_product_order(driver, base_url):
    home = HomePage(driver)
    home.open(base_url)
    results = home.search("Kids")

    results.sort_by("Price: Low to High")
    assert results.get_selected_sort_option() == "Price: Low to High"

@allure.feature("Search & Search Results")
@allure.title("Sorting by price actually reorders the displayed products")
@allure.severity(allure.severity_level.MINOR)
def test_sort_by_price_actually_reorders_products(driver, base_url):

    home = HomePage(driver)
    home.open(base_url)
    results = home.search("Kids")

    results.sort_by("Price: Low to High")
    prices = results.get_product_prices()

    assert len(prices) > 1, "Expected multiple product prices to compare"
    assert prices == sorted(prices)

@allure.feature("Search & Search Results")
@allure.title("Sorting by price High to Low should show descending order")
@allure.severity(allure.severity_level.NORMAL)
def test_sort_by_price_high_to_low_is_descending(driver, base_url):

    home = HomePage(driver)
    home.open(base_url)
    results = home.search("Kids")

    results.sort_by("Price: High to Low")
    prices = results.get_product_prices()

    assert len(prices) > 1, "Expected multiple product prices to compare"
    assert prices == sorted(prices, reverse=True)
