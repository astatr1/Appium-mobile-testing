from appium.webdriver.common.appiumby import AppiumBy

from framework.elements.button import Button
from integration.pages.base_page import BasePage


class LoginPage(BasePage):
    LOGIN_PAGE_NAME = "Login Page"
    uniq_login_page = (AppiumBy.XPATH, "//*[contains(@resource-id, 'login_button')]")
    login_later_button = Button((AppiumBy.XPATH, "//*[contains(@resource-id, 'skip_auth_button')]"), "Войти позже")

    def __init__(self):
        super().__init__(self.uniq_login_page, self.LOGIN_PAGE_NAME)

    def click_login_later_button(self):
        if self.login_later_button.is_displayed():
            self.login_later_button.click()
