from appium.webdriver.common.appiumby import AppiumBy
from framework.elements.button import Button
from framework.elements.label import Label
from integration.pages.base_page import BasePage
from integration.pages.forms.bottom_nav_form import BottomNavForm


class ProductCardPage(BasePage):
    PRODUCT_CARD_NAME = "Карточка товара"
    uniq_product_card_page = (AppiumBy.XPATH, "//*[contains(@resource-id, 'content_list')]")
    title_product = Label((AppiumBy.XPATH, "//*[contains(@resource-id, 'product_title_text')]"), "Заголовок товара")
    price_product = Label((AppiumBy.XPATH, "//*[contains(@resource-id, 'current_price_text')]"), "Цена товара")
    buy_button = Button((AppiumBy.XPATH, "//*[contains(@resource-id, 'buy_button')]"), "Купить")
    in_cart_button = Button((AppiumBy.XPATH, "//*[contains(@resource-id, 'buy_button') and contains(@text, 'В корзине')]"), "В корзине")

    def __init__(self):
        super().__init__(self.uniq_product_card_page, self.PRODUCT_CARD_NAME)
        self.bottom_navigation = BottomNavForm()

    def get_product_card_title(self):
        return self.title_product.get_text()

    def get_product_card_price(self):
        return self.price_product.get_text().replace(" ", "")[:-1]

    def click_buy_button(self):
        self.buy_button.click()

    def is_in_cart(self):
        return self.in_cart_button.is_displayed()
