
import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, ElementClickInterceptedException

from config.config import EXPLICIT_WAIT


class BasePage:

    SEARCH_INPUT = (By.CSS_SELECTOR, "input.aa-Input")

    POPUP_CLOSE_CANDIDATES = (
        By.XPATH,
        "//*[@aria-label='Close' or @aria-label='close']"
        " | //button[contains(@class,'close')]"
        " | //span[contains(@class,'close')]"
        " | //*[contains(@class,'modal-close') or contains(@class,'popup-close') or contains(@class,'btn-close')]"
        " | //button[contains(translate(text(),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'no thanks')]"
    )

    SIGN_IN_TRIGGER_CANDIDATES = [
        (By.CSS_SELECTOR, "i.w-icon-account.account-icon-header"),
        (By.XPATH, "//i[contains(@class,'account-icon-header')]/parent::*"),
        (By.XPATH, "//*[contains(@class,'account-icon-header')]"),
        (
            By.XPATH,
            "//*[self::a or self::span or self::div]"
            "[contains(translate(text(),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'sign in')]",
        ),
    ]

    PHONE_INPUT = (By.ID, "PhoneOrEmail_Popup")
    PASSWORD_INPUT = (By.ID, "Password_Popup")
    LOGIN_SUBMIT_CANDIDATES = [
        (By.ID, "dl-login-try"),
        (By.ID, "dl-login-inpage"),
    ]

    LOGIN_ERROR = (By.CSS_SELECTOR, ".validation-summary-errors")

    WISHLIST_LINK = (By.CSS_SELECTOR, "span.wishlist-label")
    COMPARE_LINK = (By.CSS_SELECTOR, "span.compare-label")
    COMPARE_EMPTY_MESSAGE = (By.XPATH, "//td[contains(text(), 'No products added to the Compare')]")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, EXPLICIT_WAIT)

    @allure.step("Open {url}")
    def open(self, url):
        """Navigate to a URL, then clear away any promotional pop-up
        that appears shortly after load."""
        self.driver.get(url)
        self.dismiss_popups()

    def find(self, locator):
        """Wait until an element is visible, then return it."""
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_all(self, locator):
        """Wait until at least one match is present, then return all matches."""
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    def click(self, locator):
        """Wait until an element is clickable, then click it."""
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type_text(self, locator, text):
        """Clear a field and type text into it."""
        field = self.find(locator)
        field.clear()
        field.send_keys(text)

    def get_text(self, locator):
        """Return the visible text of an element."""
        return self.find(locator).text

    def is_displayed(self, locator):
        """Return True/False instead of raising, for elements that may be optional."""
        try:
            return self.find(locator).is_displayed()
        except Exception:
            return False

    def find_first_match(self, locators, per_attempt_timeout=4):

        last_error = None
        for locator in locators:
            try:
                return WebDriverWait(self.driver, per_attempt_timeout).until(
                    EC.visibility_of_element_located(locator)
                )
            except TimeoutException as e:
                last_error = e
        raise last_error

    def dismiss_popups(self, timeout=3):

        try:
            close_btn = WebDriverWait(self.driver, timeout).until(
                EC.element_to_be_clickable(self.POPUP_CLOSE_CANDIDATES)
            )
            close_btn.click()
            return True
        except TimeoutException:
            pass  # no popup appeared - nothing to dismiss
        except ElementClickInterceptedException:
            pass  # something else was on top of the close button itself

        # Some modals only respond to Escape rather than a clickable button
        try:
            self.driver.find_element(By.TAG_NAME, "body").send_keys(Keys.ESCAPE)
        except Exception:
            pass
        return False

    def force_remove_overlays(self):

        self.driver.execute_script(

        )

    @property
    def current_url(self):
        return self.driver.current_url

    @allure.step("Search for '{query}'")
    def search(self, query):

        from pages.search_results_page import SearchResultsPage

        field = self.find(self.SEARCH_INPUT)
        field.clear()
        field.send_keys(query)
        field.send_keys(Keys.ENTER)

        results = SearchResultsPage(self.driver)
        results.dismiss_popups()
        return results

    def open_sign_in_popup(self):

        for locator in self.SIGN_IN_TRIGGER_CANDIDATES:
            try:
                self.wait.until(EC.element_to_be_clickable(locator)).click()
            except TimeoutException:
                continue
            try:
                WebDriverWait(self.driver, 3).until(
                    EC.visibility_of_element_located(self.PHONE_INPUT)
                )
                return
            except TimeoutException:
                continue
        raise TimeoutException(

        )

    @allure.step("Log in as {phone}")
    def login(self, phone, password):

        self.dismiss_popups()
        self.open_sign_in_popup()
        self.type_text(self.PHONE_INPUT, phone)
        self.type_text(self.PASSWORD_INPUT, password)
        self.find_first_match(self.LOGIN_SUBMIT_CANDIDATES).click()
        self.wait.until(EC.invisibility_of_element_located(self.PASSWORD_INPUT))
        return self

    def is_logged_in(self):

        try:
            self.driver.find_element(
                By.XPATH, "//*[contains(text(),'Log out') or contains(text(),'Logout')]"
            )
            return True
        except Exception:
            return False

    def get_login_error_text(self):

        try:
            return self.get_text(self.LOGIN_ERROR)
        except TimeoutException:
            return ""

    def click_wishlist(self):
        self.click(self.WISHLIST_LINK)

    def click_compare(self):
        self.click(self.COMPARE_LINK)

    def compare_shows_no_products(self):
        return self.is_displayed(self.COMPARE_EMPTY_MESSAGE)
