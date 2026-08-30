
import os

import allure
import pytest
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from config.config import BASE_URL, HEADLESS


# Load credentials from the project's .env file.
load_dotenv()

TEST_PHONE = os.getenv("OTHOBA_TEST_PHONE")
TEST_PASSWORD = os.getenv("OTHOBA_TEST_PASSWORD")


@pytest.fixture
def driver():

    options = Options()

    if HEADLESS:
        options.add_argument("--headless=new")
        options.add_argument("--window-size=1920,1080")

    drv = webdriver.Chrome(options=options)
    drv.implicitly_wait(5)

    if not HEADLESS:
        drv.maximize_window()

    yield drv
    drv.quit()


@pytest.fixture
def base_url():
    return BASE_URL


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        drv = item.funcargs.get("driver")

        if drv is not None:
            try:
                allure.attach(
                    drv.get_screenshot_as_png(),
                    name="screenshot-on-failure",
                    attachment_type=allure.attachment_type.PNG,
                )
            except Exception:
                pass  # don't let a screenshot failure mask the real test failure