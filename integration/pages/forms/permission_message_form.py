from appium.webdriver.common.appiumby import AppiumBy

from framework.elements.button import Button
from integration.pages.base_page import BasePage


class PermissionMessageForm(BasePage):
    PERMISSION_FORM_NAME = "Permission Message Form"
    uniq_permission_form = (AppiumBy.XPATH, "//*[contains(@resource-id, 'permission_message')]")
    allow_button = Button((AppiumBy.XPATH, "//*[contains(@resource-id, 'permission_allow_button')]"), "Принять разрешение")

    def __init__(self):
        super().__init__(self.uniq_permission_form, self.PERMISSION_FORM_NAME)

    def click_allow_button(self):
        if self.allow_button.is_displayed():
            self.allow_button.click()
