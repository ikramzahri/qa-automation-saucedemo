"""TC-LOGIN: authentication scenarios (positive and negative)."""
import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

PASSWORD = "secret_sauce"


@pytest.mark.smoke
def test_valid_login_opens_inventory(driver, base_url):
    """TC-LOGIN-01: a standard user reaches the product list."""
    LoginPage(driver, base_url).open().login("standard_user", PASSWORD)
    assert InventoryPage(driver, base_url).is_loaded()


@pytest.mark.parametrize(
    "username, password, expected_error",
    [
        ("locked_out_user", PASSWORD, "Sorry, this user has been locked out."),
        ("standard_user", "wrong_password", "Username and password do not match"),
        ("", PASSWORD, "Username is required"),
        ("standard_user", "", "Password is required"),
    ],
    ids=["TC-LOGIN-02 locked user", "TC-LOGIN-03 wrong password",
         "TC-LOGIN-04 empty username", "TC-LOGIN-05 empty password"],
)
def test_invalid_login_shows_error(driver, base_url, username, password, expected_error):
    page = LoginPage(driver, base_url).open()
    page.login(username, password)
    assert expected_error in page.error_message()
    assert "inventory.html" not in driver.current_url
