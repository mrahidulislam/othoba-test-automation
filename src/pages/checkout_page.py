from selenium.webdriver.common.by import By
from pages.base_page import BasePage
class CheckoutPage(BasePage):

    SAVE_ADDRESS_BUTTON = (By.CSS_SELECTOR, "input.addressBtnCheckout")

    def has_reached_address_form(self):
        return self.is_displayed(self.SAVE_ADDRESS_BUTTON)
