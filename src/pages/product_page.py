
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
class ProductPage(BasePage):
    FIRST_AVAILABLE_COLOR_LABEL = (
        By.CSS_SELECTOR,
        "ul.option-list li input[type='radio']:not([disabled]) + label"
    )
    ADD_TO_CART_BUTTON = (
        By.CSS_SELECTOR,
        ".add-to-cart-button.detailspageaddtocart"
    )
    CART_PHONE_INPUT = (By.ID, "customerPhone")
    CART_PHONE_SUBMIT = (
        By.XPATH,
        "//button[contains(@onclick,'validatePhoneNumberProductDetails')]"
    )
    CART_PASSWORD_INPUT = (By.ID, "alreadyRegisterPassword")
    CART_LOGIN_BUTTON = (
        By.XPATH,
    )
    GO_TO_CART_LINK = (
        By.CSS_SELECTOR,
        "#bar-notification a[href='/cart']"
    )
    def select_first_available_color(self):
        self.click(self.FIRST_AVAILABLE_COLOR_LABEL)

    def add_to_cart(self, phone, password):
        self.click(self.ADD_TO_CART_BUTTON)

        self.type_text(self.CART_PHONE_INPUT, phone)
        self.click(self.CART_PHONE_SUBMIT)
        self.type_text(self.CART_PASSWORD_INPUT, password)
        self.click(self.CART_LOGIN_BUTTON)
        # Wait for and click Go to Cart.
        self.click(self.GO_TO_CART_LINK)
        from pages.cart_page import CartPage
        page = CartPage(self.driver)
        page.dismiss_popups()
        return page