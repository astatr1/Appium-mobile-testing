from appium.webdriver.common.appiumby import AppiumBy
from framework.elements.button import Button
from integration.pages.base_page import BasePage
from integration.pages.forms.bottom_nav_form import BottomNavForm
from integration.pages.forms.filters.memory_carts_filter_form import \
    MemoryCartsFilterForm


class MemoryCartsPage(BasePage):
    MEMORY_CARTS_PAGE_NAME = "Карты памяти"

    uniq_memory_carts_page = (AppiumBy.XPATH, "//*[@text='Карты памяти']")
    filter_button = Button((AppiumBy.XPATH, "//*[contains(@resource-id, 'filter_button')]"), "Фильтры")
    tooltip = Button((AppiumBy.XPATH, "//*[contains(@resource-id, 'favorite_image')]"), "Подсказка")

    def __init__(self):
        super().__init__(self.uniq_memory_carts_page, self.MEMORY_CARTS_PAGE_NAME)
        self.bottom_navigation = BottomNavForm()
        self.filter = MemoryCartsFilterForm()

    def click_filter_button(self):
        self.filter_button.click()

    def click_tooltip(self):
        self.tooltip.click()

    @staticmethod
    def is_filter_applied(filter_name) -> bool:
        locator = (AppiumBy.XPATH, f"//*[contains(@resource-id, 'title_text') and contains(@text, '{filter_name}')]")
        button = Button(locator, filter_name)
        return button.is_displayed()
