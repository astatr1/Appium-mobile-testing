from appium.webdriver.common.appiumby import AppiumBy
from framework.elements.button import Button
from integration.pages.base_page import BasePage
from integration.pages.forms.bottom_nav_form import BottomNavForm


class CatalogPage(BasePage):
    CATALOG_PAGE_NAME = "Catalog"

    uniq_catalog_page = (AppiumBy.XPATH, "//*[contains(@resource-id, 'search_edit')]")
    accessories_and_services_button = Button((AppiumBy.XPATH, "//*[contains(@resource-id, 'title_text') and @text='Аксессуары и услуги']"), "Аксессуары и услуги")

    def __init__(self):
        super().__init__(self.uniq_catalog_page, self.CATALOG_PAGE_NAME)
        self.bottom_navigation = BottomNavForm()

    def click_accessories_and_services_button(self):
        self.accessories_and_services_button.scroll_and_click()
