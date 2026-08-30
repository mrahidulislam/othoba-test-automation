
import re

import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, StaleElementReferenceException

from pages.base_page import BasePage

_LOWER = "translate(text(),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz')"

class SearchResultsPage(BasePage):
    HEADING = (By.CSS_SELECTOR, ".vendor-page-title h1, h1")
    RESULT_COUNT_TEXT = (By.XPATH, f"//span[contains({_LOWER}, 'products found')]")
    SORT_BY_DROPDOWN = (By.ID, "orderby")
    PAGE_SIZE_DROPDOWN = (By.CSS_SELECTOR, "select[id*='limit'], select[name*='limit']")
    PRODUCT_CARDS = (By.CSS_SELECTOR, ".product-item, .product-card, .item-box, div.product-item")

    PRODUCT_PRICES = (By.CSS_SELECTOR, "ins.new-price, [id^='price_']")

    def get_heading_text(self):
        return self.get_text(self.HEADING)

    def get_result_count_text(self):
        return self.get_text(self.RESULT_COUNT_TEXT)

    def get_result_count(self):
        try:
            digits = "".join(ch for ch in self.get_result_count_text() if ch.isdigit())
            return int(digits) if digits else 0
        except Exception:

            return self.get_product_count_on_page()

    def get_product_count_on_page(self):
        return len(self.find_all(self.PRODUCT_CARDS))

    def _first_price_text(self):
        try:
            return self.find(self.PRODUCT_PRICES).text
        except TimeoutException:
            return None

    @allure.step("Sort results by '{option_text}'")
    def sort_by(self, option_text):

        before = self._first_price_text()

        Select(self.find(self.SORT_BY_DROPDOWN)).select_by_visible_text(option_text)

        if before is not None:
            try:
                WebDriverWait(self.driver, 6).until(lambda d: self._first_price_text() != before)
            except TimeoutException:
                pass  # new first price may coincidentally match the old one - not fatal

    def get_selected_sort_option(self):
        return Select(self.find(self.SORT_BY_DROPDOWN)).first_selected_option.text

    def set_page_size(self, size_text):
        Select(self.find(self.PAGE_SIZE_DROPDOWN)).select_by_visible_text(str(size_text))

    def get_product_prices(self):

        prices = []
        for el in self.find_all(self.PRODUCT_PRICES):
            try:
                text = el.text
            except StaleElementReferenceException:
                continue
            match = re.search(r"\d[\d,]*\.?\d*", text)
            if match:
                try:
                    prices.append(float(match.group().replace(",", "")))
                except ValueError:
                    continue
        return prices
