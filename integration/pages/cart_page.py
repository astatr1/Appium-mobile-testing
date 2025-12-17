from appium.webdriver.common.appiumby import AppiumBy
from framework.elements.button import Button
from framework.elements.label import Label
from integration.pages.base_page import BasePage
from integration.pages.forms.bottom_nav_form import BottomNavForm


class CartPage(BasePage):
    CART_PAGE_NAME = "Корзина"
    uniq_cart_page = (AppiumBy.XPATH, "//*[contains(@resource-id, 'title_text') and @text='Корзина']")
    empty_cart_page = Label((AppiumBy.XPATH, "//*[contains(@resource-id, 'empty_content_view')]"), "Пустая корзина")
    catalog_button = Button((AppiumBy.XPATH, "//*[contains(@resource-id, 'empty_content_action_button')]"), "Перейти в каталог")

    def __init__(self):
        super().__init__(self.uniq_cart_page, self.CART_PAGE_NAME)
        self.bottom_navigation = BottomNavForm()

    def is_empty_cart_page(self) -> bool:
        return self.empty_cart_page.is_displayed()

    def is_catalog_button_displayed(self) -> bool:
        return self.catalog_button.is_displayed()
