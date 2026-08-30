# Othoba.com Test Automation (POM)

Shared scaffold for the group's Selenium + Python + Pytest automation, using
the Page Object Model.

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env
```

Then open `.env` and fill in real test credentials (ask a teammate if you
don't have them). `.env` is gitignored - it never gets committed or shared
in the zip's history, only `.env.example` (with placeholder values) does.

## Run all tests

```bash
pytest
```

The first run should execute `test_setup_sanity.py`, which just opens the
homepage and checks the title. If that passes, the scaffold works and you're
ready to add your own page.

## Faster runs (optional)

Each test launches its own Chrome window against the live site, so a full
run taking a couple of minutes is normal, not a sign something's wrong. To
speed it up once things are stable, run headless (no visible browser
window):

```powershell
$env:HEADLESS="true"; pytest
```

(macOS/Linux: `HEADLESS=true pytest`.) Leave it off while still actively
debugging - watching the actual browser is often the fastest way to see
what's really happening.

## Generate the Allure report

Every `pytest` run now also writes raw results into `allure-results/`
(configured in `pytest.ini`). Turning those into an actual viewable report
needs the separate Allure command-line tool - `pip install allure-pytest`
only produces the raw files, not the report itself.

Install the CLI once (pick one):

```bash
npm install -g allure-commandline
# or, if you use Scoop:
scoop install allure
```

Then, after any `pytest` run:

```bash
allure serve allure-results
```

This builds the report and opens it in your browser in one step - the
easiest option for checking results locally. To save a static copy instead
(e.g. to submit alongside the project):

```bash
allure generate allure-results -o allure-report --clean
```

Both `allure-results/` and `allure-report/` are gitignored - they're
generated output, not something to hand-edit or commit.

## Structure

```
automation_project/
├── config/          # Shared settings: BASE_URL, wait times, test credentials
├── src/
│   ├── pages/       # Page Objects - locators + page actions, inherit BasePage
│   └── tests/       # Test scripts - the actual assertions, plus conftest.py
├── .env             # Real credentials - gitignored, not shared
├── .env.example     # Template showing expected variable names
├── pytest.ini
└── requirements.txt
```

## Adding your page

1. Create `src/pages/<your_page>_page.py`:

```python
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class YourPage(BasePage):
    SOME_LOCATOR = (By.CSS_SELECTOR, "...")

    def do_something(self):
        self.click(self.SOME_LOCATOR)
```

2. Create `src/tests/test_<your_page>.py`:

```python
from pages.your_page_page import YourPage


def test_something(driver, base_url):
    page = YourPage(driver)
    page.open(base_url)
    page.do_something()
    assert ...
```

3. Run `pytest` from the project root - your test runs alongside the other
   two members' automatically.

## Notes

- No `drivers/` folder: Selenium 4's built-in manager resolves the right
  chromedriver automatically. Add an empty one back if your teacher expects
  to see it in the folder listing - it just won't hold anything.
- Chrome is the target browser for all three scripts, for consistency.
- Never put real credentials directly in a `.py` file - use `.env`
  (see Setup above). This matters even for a class project: these zips get
  shared between teammates and often end up on GitHub for a portfolio.
