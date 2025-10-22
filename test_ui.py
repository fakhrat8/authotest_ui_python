from login_page import LoginPage
from inventory_page import InventoryPage
from checkout_page import CheckoutPage
from remove_page import RemovePage
import time

def test_checkout_order(browser):
    page = browser.new_page()
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)
    checkout_page = CheckoutPage(page)
    remove_page = RemovePage(page)

    login_page.login('standard_user', 'secret_sauce')
    time.sleep(1)
    inventory_page.add_item_to_cart("sauce-labs-backpack")
    time.sleep(1)
    inventory_page.add_item_to_cart("sauce-labs-bike-light")
    time.sleep(1)
    inventory_page.add_item_to_cart("sauce-labs-bolt-t-shirt")
    time.sleep(1)
    inventory_page.open_cart()
    time.sleep(1)
    remove_page.remove("sauce-labs-bike-light")
    time.sleep(1)
    checkout_page.start_checkout()
    time.sleep(1)
    checkout_page.fill_checkout_form('John', 'Doe', '12345')
    time.sleep(1)