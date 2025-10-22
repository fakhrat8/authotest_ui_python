from base_page import BasePage


class InventoryPage(BasePage):
    SHOPPING_CART_LINK_SELECTOR = '[data-test="shopping-cart-link"]'

    def __init__(self, page):
        super().__init__(page)
        self._endpoint = 'inventory.html'

    def add_item_to_cart(self, item_name):
        # item_name = data-test товара (например: "sauce-labs-backpack")
        selector = f'[data-test="add-to-cart-{item_name}"]'
        self.wait_for_selector_and_click(selector)

    def open_cart(self):
        self.wait_for_selector_and_click(self.SHOPPING_CART_LINK_SELECTOR)
