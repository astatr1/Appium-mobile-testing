from appium.webdriver.common.appiumby import AppiumBy

from framework.elements.button import Button
from integration.pages.base_page import BasePage
from integration.pages.forms.bottom_nav_form import BottomNavForm


class ProfilePage(BasePage):
    PROFILE_PAGE_NAME = "Профиль"
    uniq_profile_page = (AppiumBy.XPATH, "//*[contains(@resource-id, 'toolbar')]//*[contains(@text, 'Профиль')]")
    login_button = Button((AppiumBy.XPATH, "//*[contains(@resource-id, 'login_button')]"), "Войти")
    current_city_button = Button((AppiumBy.XPATH, "//*[contains(@resource-id, 'settlement_text')]"), "Город")
    favorites_button = Button((AppiumBy.XPATH, "//*[contains(@resource-id, 'button_text') and @text='Избранное']"), "Избранное")

    def __init__(self):
        super().__init__(self.uniq_profile_page, self.PROFILE_PAGE_NAME)
        self.bottom_navigation = BottomNavForm()

    def login_button_is_displayed(self) -> bool:
        return self.login_button.is_displayed()

    def get_current_city(self) -> str:
        return self.current_city_button.get_visible_text()

    def click_favorites_button(self):
        if self.favorites_button.is_displayed():
            self.favorites_button.click()
