"""Shared pytest fixtures: browser setup, base URLs and screenshots on failure."""
import os
from pathlib import Path

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

BASE_URL = os.getenv("BASE_URL", "https://www.saucedemo.com")
API_URL = os.getenv("API_URL", "https://restful-booker.herokuapp.com")
SCREENSHOT_DIR = Path("reports/screenshots")


def pytest_addoption(parser):
    parser.addoption("--headed", action="store_true", help="Show the browser window")


@pytest.fixture(scope="session")
def base_url():
    return BASE_URL


@pytest.fixture(scope="session")
def api_url():
    return API_URL


@pytest.fixture
def driver(request):
    options = Options()
    if not request.config.getoption("--headed"):
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1366,900")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    # Avoid Chrome's "change your password" pop-up, which blocks clicks on the demo site
    options.add_experimental_option(
        "prefs",
        {"credentials_enable_service": False, "profile.password_manager_enabled": False,
         "profile.password_manager_leak_detection": False},
    )
    drv = webdriver.Chrome(options=options)
    drv.implicitly_wait(0)
    yield drv
    drv.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Save a screenshot when a UI test fails, so the defect report has evidence."""
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed and "driver" in item.fixturenames:
        SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)
        drv = item.funcargs["driver"]
        drv.save_screenshot(str(SCREENSHOT_DIR / f"{item.name}.png"))
