from appium.webdriver.common.appiumby import AppiumBy
from framework.elements.button import Button
from framework.elements.label import Label
from integration.pages.base_page import BasePage
from integration.pages.forms.bottom_nav_form import BottomNavForm
from integration.pages.forms.product_list.bottom_delete_confirmation_form import \
    BottomDeleteConfirmationForm


class CartPage(BasePage):
    CART_PAGE_NAME = "Корзина"
    uniq_cart_page = (AppiumBy.XPATH, "//*[contains(@resource-id, 'title_text') and @text='Корзина']")
    empty_cart_page = Label((AppiumBy.XPATH, "//*[contains(@resource-id, 'empty_content_view')]"), "Пустая корзина")
    catalog_button = Button((AppiumBy.XPATH, "//*[contains(@resource-id, 'empty_content_action_button')]"), "Перейти в каталог")
    total_sum = Label((AppiumBy.XPATH, "//*[contains(@resource-id, 'total_sum_text')]"), "Сумма корзины")
    snackbar = Label((AppiumBy.XPATH, "//*[contains(@resource-id, 'snackbar_text') and contains(@text, 'Товар удален')]"), "Snackbar")

    def __init__(self):
        super().__init__(self.uniq_cart_page, self.CART_PAGE_NAME)
        self.bottom_navigation = BottomNavForm()
        self.bottom_delete_confirmation = BottomDeleteConfirmationForm()

    def is_empty_cart_page(self) -> bool:
        return self.empty_cart_page.is_displayed()

    def is_catalog_button_displayed(self) -> bool:
        return self.catalog_button.is_displayed()

    def get_total_sum(self) -> str:
        total_sum = self.total_sum.get_text()
        return str(total_sum).replace(" ", "")[:-1]

    def is_snackbar_displayed(self) -> bool:
        return self.snackbar.is_displayed()
