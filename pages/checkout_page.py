from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CartPage(BasePage):
    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    CHECKOUT = (By.ID, "checkout")

    def item_count(self):
        self.find(self.CHECKOUT)  # wait until the cart page has loaded
        return len(self.driver.find_elements(*self.CART_ITEMS))

    def checkout(self):
        self.click(self.CHECKOUT)


class CheckoutPage(BasePage):
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE = (By.ID, "continue")
    FINISH = (By.ID, "finish")
    ERROR = BasePage.data_test("error")
    SUBTOTAL = BasePage.data_test("subtotal-label")
    COMPLETE_HEADER = BasePage.data_test("complete-header")

    def fill_information(self, first, last, postal):
        self.type(self.FIRST_NAME, first)
        self.type(self.LAST_NAME, last)
        self.type(self.POSTAL_CODE, postal)
        self.click(self.CONTINUE)

    def error_message(self):
        return self.find(self.ERROR).text

    def subtotal(self):
        # "Item total: $39.98" -> 39.98
        return float(self.find(self.SUBTOTAL).text.split("$")[1])

    def finish(self):
        self.click(self.FINISH)

    def confirmation(self):
        return self.find(self.COMPLETE_HEADER).text
