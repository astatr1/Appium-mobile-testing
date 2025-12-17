from appium.webdriver.common.appiumby import AppiumBy

from framework.elements.button import Button
from integration.pages.base_page import BasePage


class BottomNavForm(BasePage):
    BOTTOM_NAV_FORM_NAME = "Нижняя панель навигации"
    uniq_bottom_nav_form = (AppiumBy.XPATH, "//*[contains(@resource-id, 'bottom_nav')]")
    cart_button = Button((AppiumBy.XPATH, "//*[contains(@resource-id, 'nav_cart')]"), "Корзина")
    profile_button = Button((AppiumBy.XPATH, "//*[contains(@resource-id, 'nav_profile')]"), "Профиль")

    def __init__(self):
        super().__init__(self.uniq_bottom_nav_form, self.BOTTOM_NAV_FORM_NAME)

    def click_cart_button(self):
        if self.cart_button.is_displayed():
            self.cart_button.click()

    def click_profile_button(self):
        if self.profile_button.is_displayed():
            self.profile_button.click()