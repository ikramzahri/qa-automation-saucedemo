"""TC-INV: product list, sorting and cart badge."""
import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


def login_as(driver, base_url, user="standard_user"):
    LoginPage(driver, base_url).open().login(user, "secret_sauce")
    return InventoryPage(driver, base_url)


@pytest.mark.parametrize(
    "option, key, reverse",
    [("az", "name", False), ("za", "name", True), ("lohi", "price", False), ("hilo", "price", True)],
    ids=["TC-INV-01 name A-Z", "TC-INV-02 name Z-A", "TC-INV-03 price low-high", "TC-INV-04 price high-low"],
)
def test_sorting(driver, base_url, option, key, reverse):
    page = login_as(driver, base_url)
    page.sort_by(option)
    values = page.item_names() if key == "name" else page.item_prices()
    assert values == sorted(values, reverse=reverse)


@pytest.mark.smoke
def test_cart_badge_follows_add_and_remove(driver, base_url):
    """TC-INV-05: the badge counts items added and removed."""
    page = login_as(driver, base_url)
    page.add_to_cart("sauce-labs-backpack")
    page.add_to_cart("sauce-labs-bike-light")
    assert page.cart_count() == 2
    page.remove_from_cart("sauce-labs-backpack")
    assert page.cart_count() == 1


# --- Defect detection --------------------------------------------------------
# "problem_user" is a test account the demo site ships with known defects.
# These tests are expected to FAIL: they show the suite catches real bugs.
# Each one is documented in docs/bug_reports.md.

@pytest.mark.xfail(reason="BUG-01: products show the same image for problem_user", strict=False)
def test_each_product_has_its_own_image(driver, base_url):
    """TC-INV-06"""
    page = login_as(driver, base_url, "problem_user")
    sources = page.image_sources()
    assert len(set(sources)) == len(sources)


@pytest.mark.xfail(reason="BUG-02: sorting Z-A has no effect for problem_user", strict=False)
def test_sorting_works_for_problem_user(driver, base_url):
    """TC-INV-07"""
    page = login_as(driver, base_url, "problem_user")
    page.sort_by("za")
    names = page.item_names()
    assert names == sorted(names, reverse=True)
