from appium.webdriver.common.appiumby import AppiumBy

from framework.elements.button import Button
from framework.elements.label import Label
from integration.pages.base_page import BasePage
from integration.pages.forms.bottom_nav_form import BottomNavForm


class FavoritesPage(BasePage):
    FAVORITES_PAGE_NAME = "Избранное"
    uniq_favorites_page = (AppiumBy.XPATH, "//*[contains(@resource-id, 'toolbar')]//*[contains(@text, 'Избранное')]")
    empty_favorites_label = Label((AppiumBy.XPATH, "//*[contains(@resource-id, 'empty_content_summary_text')]"), "Избранное пусто")
    login_button = Button((AppiumBy.XPATH, "//*[contains(@resource-id, 'login_button')]"), "Войти в профиль")
    catalog_button = Button((AppiumBy.XPATH, "//*[contains(@resource-id, 'empty_content_action_button')]"),"Перейти в каталог")

    def __init__(self):
        super().__init__(self.uniq_favorites_page, self.FAVORITES_PAGE_NAME)
        self.bottom_navigation = BottomNavForm()

    def is_empty_favorites(self) -> bool:
        return self.empty_favorites_label.is_displayed()

    def is_login_button_displayed(self) -> bool:
        return self.login_button.is_displayed()

    def is_catalog_button_displayed(self) -> bool:
        return self.catalog_button.is_displayed()