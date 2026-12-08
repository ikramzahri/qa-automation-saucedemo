"""TC-CHK: end-to-end purchase and form validation."""
import pytest

from pages.checkout_page import CartPage, CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


def cart_with_two_items(driver, base_url, user="standard_user"):
    LoginPage(driver, base_url).open().login(user, "secret_sauce")
    inventory = InventoryPage(driver, base_url)
    inventory.add_to_cart("sauce-labs-backpack")      # $29.99
    inventory.add_to_cart("sauce-labs-bike-light")    # $9.99
    inventory.open_cart()
    return CartPage(driver, base_url)


@pytest.mark.smoke
def test_end_to_end_purchase(driver, base_url):
    """TC-CHK-01: login, add two items, check the total, place the order."""
    cart = cart_with_two_items(driver, base_url)
    assert cart.item_count() == 2
    cart.checkout()
    checkout = CheckoutPage(driver, base_url)
    checkout.fill_information("Ikram", "Zahri", "25000")
    assert checkout.subtotal() == pytest.approx(29.99 + 9.99)
    checkout.finish()
    assert checkout.confirmation() == "Thank you for your order!"


@pytest.mark.parametrize(
    "first, last, postal, expected_error",
    [
        ("", "Zahri", "25000", "First Name is required"),
        ("Ikram", "", "25000", "Last Name is required"),
        ("Ikram", "Zahri", "", "Postal Code is required"),
    ],
    ids=["TC-CHK-02 no first name", "TC-CHK-03 no last name", "TC-CHK-04 no postal code"],
)
def test_checkout_form_validation(driver, base_url, first, last, postal, expected_error):
    cart = cart_with_two_items(driver, base_url)
    cart.checkout()
    checkout = CheckoutPage(driver, base_url)
    checkout.fill_information(first, last, postal)
    assert expected_error in checkout.error_message()


@pytest.mark.xfail(reason="BUG-03: last name field cannot be filled for problem_user", strict=False)
def test_problem_user_can_complete_checkout(driver, base_url):
    """TC-CHK-05"""
    cart = cart_with_two_items(driver, base_url, "problem_user")
    cart.checkout()
    checkout = CheckoutPage(driver, base_url)
    checkout.fill_information("Ikram", "Zahri", "25000")
    checkout.finish()
    assert checkout.confirmation() == "Thank you for your order!"
