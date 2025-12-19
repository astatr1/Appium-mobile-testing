import re
from appium.webdriver.common.appiumby import AppiumBy
from framework.elements.button import Button
from framework.elements.label import Label
from integration.pages.base_page import BasePage


class BottomNavForm(BasePage):
    BOTTOM_NAV_FORM_NAME = "Нижняя панель навигации"
    uniq_bottom_nav_form = (AppiumBy.XPATH, "//*[contains(@resource-id, 'bottom_nav')]")
    catalog_button = Button((AppiumBy.XPATH, "//*[contains(@resource-id, 'nav_catalog')]"), "Каталог")
    cart_button = Button((AppiumBy.XPATH, "//*[contains(@resource-id, 'nav_cart')]"), "Корзина")
    count_products_in_cart = Label((AppiumBy.XPATH, "//*[contains(@resource-id, 'nav_cart') and contains(@content-desc, 'Корзина,')]"), "Количество товаров в корзине")
    profile_button = Button((AppiumBy.XPATH, "//*[contains(@resource-id, 'nav_profile')]"), "Профиль")

    def __init__(self):
        super().__init__(self.uniq_bottom_nav_form, self.BOTTOM_NAV_FORM_NAME)

    def click_cart_button(self):
        if self.cart_button.is_displayed():
            self.cart_button.click()

    def click_profile_button(self):
        if self.profile_button.is_displayed():
            self.profile_button.click()

    def click_catalog_button(self):
        if self.catalog_button.is_displayed():
            self.catalog_button.click()

    def get_count_products_in_cart(self) -> int:
        if self.count_products_in_cart.is_displayed():
            raw_text = self.count_products_in_cart.get_attribute("content-desc")
            match = re.search(r'\d+', raw_text)
            if match:
                return int(match.group())
        return 0
