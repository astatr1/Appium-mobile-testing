from appium.webdriver.common.appiumby import AppiumBy

from framework.elements.button import Button
from integration.pages.base_page import BasePage
from integration.pages.forms.bottom_nav_form import BottomNavForm


class MainPage(BasePage):
    MAIN_PAGE_NAME = "Главная страница"
    uniq_main_page = (AppiumBy.XPATH, "//*[contains(@resource-id, 'recycler_view')]")
    change_current_settlement_button = Button((AppiumBy.XPATH, "//*[contains(@resource-id, 'change_current_settlement_button')]"), "Изменение города")

    def __init__(self):
        super().__init__(self.uniq_main_page, self.MAIN_PAGE_NAME)
        self.bottom_navigation = BottomNavForm()

    def get_current_city(self):
        return self.change_current_settlement_button.get_visible_text()
