from selenium.webdriver.common.by import By
from pages.base_page import BasePage
class CategoryPage(BasePage):

    FIRST_PRODUCT_LINK = (By.XPATH, "(//a[.//img[contains(@src,'collectionpointIcon')]])[1]")

    def open_first_product(self):
        self.click(self.FIRST_PRODUCT_LINK)
        from pages.product_page import ProductPage
        page = ProductPage(self.driver)
        page.dismiss_popups()
        return page

    def check_attribute_filter(self, option_id):
   
        self.click((By.CSS_SELECTOR, f"input[data-option-id='{option_id}']"))

    def check_brand_filter(self, manufacturer_id):

        self.click((By.CSS_SELECTOR, f"input[data-manufacturer-id='{manufacturer_id}']"))

    def is_product_visible(self, product_href):

        return self.is_displayed((By.CSS_SELECTOR, f"a[href='{product_href}']"))
