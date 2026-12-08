from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage


class InventoryPage(BasePage):
    TITLE = BasePage.data_test("title")
    ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    ITEM_PRICES = (By.CLASS_NAME, "inventory_item_price")
    ITEM_IMAGES = (By.CSS_SELECTOR, ".inventory_item img")
    SORT_SELECT = BasePage.data_test("product-sort-container")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")

    def is_loaded(self):
        return "inventory.html" in self.driver.current_url and self.find(self.TITLE).text == "Products"

    def add_to_cart(self, product_slug):
        self.click(self.data_test(f"add-to-cart-{product_slug}"))

    def remove_from_cart(self, product_slug):
        self.click(self.data_test(f"remove-{product_slug}"))

    def cart_count(self):
        if not self.is_present(self.CART_BADGE):
            return 0
        return int(self.driver.find_element(*self.CART_BADGE).text)

    def sort_by(self, value):
        """value: 'az', 'za', 'lohi' or 'hilo'"""
        Select(self.find(self.SORT_SELECT)).select_by_value(value)

    def item_names(self):
        return [e.text for e in self.find_all(self.ITEM_NAMES)]

    def item_prices(self):
        return [float(e.text.replace("$", "")) for e in self.find_all(self.ITEM_PRICES)]

    def image_sources(self):
        return [e.get_attribute("src") for e in self.find_all(self.ITEM_IMAGES)]

    def open_cart(self):
        self.click(self.CART_LINK)
