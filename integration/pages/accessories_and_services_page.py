from appium.webdriver.common.appiumby import AppiumBy
from framework.elements.button import Button
from integration.pages.base_page import BasePage
from integration.pages.forms.bottom_nav_form import BottomNavForm


class AccessoriesAndServicesPage(BasePage):
    ACCESSORIES_AND_SERVICES_PAGE_NAME = "Аксессуары и услуги"

    uniq_accesories_and_services_page = (AppiumBy.XPATH, "//*[@text='Аксессуары и услуги']")
    mobile_devices_button = Button((AppiumBy.XPATH, "//*[contains(@resource-id, 'title_text') and @text='Для мобильных устройств']"), "Для мобильных устройств")

    def __init__(self):
        super().__init__(self.uniq_accesories_and_services_page, self.ACCESSORIES_AND_SERVICES_PAGE_NAME)
        self.bottom_navigation = BottomNavForm()

    def click_mobile_devices_button(self):
        self.mobile_devices_button.scroll_and_click()
