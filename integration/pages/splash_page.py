from appium.webdriver.common.appiumby import AppiumBy
from framework.driver.appium_driver import AppiumDriver
from framework.elements.label import Label
from integration.pages.base_page import BasePage
from framework.elements.button import Button


class SplashPage(BasePage):
    SPLASH_PAGE_NAME = "SplashPage"
    uniq_splash_page = (AppiumBy.XPATH, "//*[contains(@resource-id, 'change_current_settlement_button')]")
    current_city_label = Label((AppiumBy.XPATH, "//*[contains(@resource-id, 'current_settlement_text')]"), "Город")
    confirm_current_city_button = Button((AppiumBy.XPATH, "//*[contains(@resource-id, 'confirm_current_settlement_button')]"), "Все верно")

    def __init__(self):
        super().__init__(self.uniq_splash_page, self.SPLASH_PAGE_NAME)

    def is_first_launch(self, package_name: str):
        current_package = AppiumDriver().driver().current_package
        assert current_package == package_name, "Запущено не то приложение"
        splash_button = Button(self.uniq_splash_page, "Смена города")
        return splash_button.is_displayed()

    def get_current_city(self):
        return self.current_city_label.get_visible_text().removesuffix("?")

    def click_confirm_current_city_button(self):
        if self.confirm_current_city_button.is_displayed():
            self.confirm_current_city_button.click()
