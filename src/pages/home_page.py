from selenium.webdriver.common.by import By
from pages.base_page import BasePage
class HomePage(BasePage):
    SMARTPHONE_CATEGORY_LINK = (By.CSS_SELECTOR, "a[href='/smartphone']")

    def go_to_smartphone_category(self):
        self.click(self.SMARTPHONE_CATEGORY_LINK)
        from pages.category_page import CategoryPage
        page = CategoryPage(self.driver)
        page.dismiss_popups()
        return page
