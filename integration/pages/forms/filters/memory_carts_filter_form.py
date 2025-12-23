from appium.webdriver.common.appiumby import AppiumBy
from framework.elements.button import Button
from framework.elements.checkbox import Checkbox
from integration.pages.base_page import BasePage


class MemoryCartsFilterForm(BasePage):
    MEMORY_CARTS_FILTER_FORM_NAME = "Фильтр карт памяти"
    uniq_filter_form = (AppiumBy.XPATH, "//*[contains(@text, 'Фильтры')]")
    apply_button = Button((AppiumBy.XPATH, "//*[contains(@resource-id, 'apply_button')]"), "Применить")

    def __init__(self):
        super().__init__(self.uniq_filter_form, self.MEMORY_CARTS_FILTER_FORM_NAME)

    @staticmethod
    def click_filter_category_button(category):
        locator = (
            AppiumBy.XPATH,
            f"//*[contains(@resource-id, 'title_text') and contains(@text, '{category}')]")
        button = Button(locator, category)
        button.scroll_to_element().click()

    @staticmethod
    def click_capacity_checkbox(capacity):
        locator = (
            AppiumBy.XPATH,
            f"//*[contains(@resource-id, 'check') and contains(@text, '{capacity}')]"
        )
        checkbox = Checkbox(locator, f"Объем {capacity} ГБ")
        checkbox.scroll_to_element().click()

    def click_apply_button(self):
        if self.apply_button.is_displayed():
            self.apply_button.click()
