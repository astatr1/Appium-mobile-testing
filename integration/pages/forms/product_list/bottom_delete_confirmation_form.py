from appium.webdriver.common.appiumby import AppiumBy
from framework.elements.button import Button
from integration.pages.base_page import BasePage


class BottomDeleteConfirmationForm(BasePage):
    BOTTOM_DEL_CONFIRM_FORM_NAME = "Нижняя панель подтверждения удаления"
    uniq_bottom_delete_form = (AppiumBy.XPATH, "//*[contains(@resource-id, 'design_bottom_sheet')]")
    delete_button = Button((AppiumBy.XPATH, "//*[contains(@resource-id, 'positive_button')]"), "Удалить")
    cancel_button = Button((AppiumBy.XPATH, "//*[contains(@resource-id, 'negative_button')]"), "Отмена")

    def __init__(self):
        super().__init__(self.uniq_bottom_delete_form, self.BOTTOM_DEL_CONFIRM_FORM_NAME)

    def click_delete_button(self):
        self.delete_button.click()

    def click_cancel_button(self):
        self.cancel_button.click()
