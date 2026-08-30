import allure

from pages.home_page import HomePage
from config.config import TEST_PHONE, TEST_PASSWORD


@allure.feature("Sign In")
@allure.title("User can log in with valid credentials")
@allure.severity(allure.severity_level.CRITICAL)
def test_login_with_valid_credentials(driver, base_url):
    assert TEST_PHONE and TEST_PASSWORD, (
        "OTHOBA_TEST_PHONE / OTHOBA_TEST_PASSWORD are not set - "
        "copy .env.example to .env and fill in real values"
    )
    home = HomePage(driver)
    home.open(base_url)
    home.login(TEST_PHONE, TEST_PASSWORD)

    assert home.is_logged_in()


@allure.feature("Sign In")
@allure.title("Login is rejected with an incorrect password")
@allure.severity(allure.severity_level.NORMAL)
def test_login_with_wrong_password_does_not_log_in(driver, base_url):
    assert TEST_PHONE, "OTHOBA_TEST_PHONE is not set - see .env.example"
    home = HomePage(driver)
    home.open(base_url)

    home.open_sign_in_popup()
    home.type_text(home.PHONE_INPUT, TEST_PHONE)
    home.type_text(home.PASSWORD_INPUT, "definitely-the-wrong-password")
    home.find_first_match(home.LOGIN_SUBMIT_CANDIDATES).click()

    error_text = home.get_login_error_text().lower()
    assert "unsuccessful" in error_text or "not valid" in error_text
