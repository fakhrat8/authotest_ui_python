from base_page import BasePage


class RemovePage(BasePage):

  def __init__(self, page):
        super().__init__(page)
        self._endpoint = 'cart.html'

  def remove(self, item_remove_name):
        selector = f'[data-test="remove-{item_remove_name}"]'
        self.wait_for_selector_and_click(selector)
