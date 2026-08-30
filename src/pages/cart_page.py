from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage
class CartPage(BasePage):

    CART_MAIN = (
        By.CSS_SELECTOR,
    )

    CART_PRODUCT_ROW = (
        By.CSS_SELECTOR,
    )
    ITEM_CHECKBOX = (
        By.CSS_SELECTOR,
    )
    def wait_for_cart_page(self):
        self.wait.until(
            EC.presence_of_element_located(self.CART_MAIN)
        )
        self.wait.until(
            EC.presence_of_element_located(self.CART_PRODUCT_ROW)
        )
        return self

    def is_cart_loaded(self):
        try:
            self.wait.until(
                EC.presence_of_element_located(self.CART_MAIN)
            )
            self.wait.until(
                EC.presence_of_element_located(self.CART_PRODUCT_ROW)
            )
            return True
        except Exception:
            return False