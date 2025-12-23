from appium.webdriver.common.appiumby import AppiumBy
from framework.elements.button import Button
from integration.pages.base_page import BasePage
from integration.pages.forms.bottom_nav_form import BottomNavForm


class MobileDevicesPage(BasePage):
    MOBILE_DEVICES_PAGE_NAME = "Аксессуары и услуги"

    uniq_mobile_devices_page = (AppiumBy.XPATH, "//*[@text='Для мобильных устройств']")
    memory_carts_button = Button((AppiumBy.XPATH,
                                    "//*[contains(@resource-id, 'title_text') and @text='Карты памяти']"),
                                   "Карты памяти")

    def __init__(self):
        super().__init__(self.uniq_mobile_devices_page, self.MOBILE_DEVICES_PAGE_NAME)
        self.bottom_navigation = BottomNavForm()

    def click_memory_carts_button(self):
        self.memory_carts_button.scroll_and_click()
