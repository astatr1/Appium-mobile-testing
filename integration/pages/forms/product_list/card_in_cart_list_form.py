from appium.webdriver.common.appiumby import AppiumBy
from selenium.common import NoSuchElementException
from framework.driver.appium_driver import AppiumDriver
from integration.pages.base_page import BasePage


class CardInCartListForm(BasePage):
    PRODUCT_CARD_FORM_NAME = "Карточка товара"
    uniq_product_card_form = (AppiumBy.XPATH, "//*[contains(@resource-id, 'cart_list')]")

    def __init__(self, index: int = 0):
        self.__index = index
        super().__init__(self.uniq_product_card_form, self.PRODUCT_CARD_FORM_NAME)

    def _get_product_card_element_by_index(self):
        if self.__index == 0:
            return AppiumDriver().driver().find_element(AppiumBy.XPATH,
                                                         f"//*[contains(@resource-id, 'item_card')]")
        else:
            return AppiumDriver().driver().find_element(AppiumBy.XPATH,
                                                         f"(//*[contains(@resource-id, 'item_card')])[{self.__index}]")

    def is_product_card_displayed(self) -> bool:
        try:
            return self._get_product_card_element_by_index().is_displayed()
        except (NoSuchElementException, IndexError):
            return False

    def is_product_card_not_displayed(self) -> bool:
        return not self.is_product_card_displayed()

    def get_product_title(self) -> str:
        card_element = self._get_product_card_element_by_index()
        title = card_element.find_element(AppiumBy.XPATH,
                                          ".//*[contains(@resource-id, 'product_title_text')]")
        return title.text

    def get_product_price(self) -> str:
        card_element = self._get_product_card_element_by_index()
        price = card_element.find_element(AppiumBy.XPATH,
                                          ".//*[contains(@resource-id, 'cart_item_sum_view_current_sum_text')]")
        raw_price = price.text
        return str(raw_price).replace(" ", "")[:-1]

    def click_decrement_product_button(self):
        card_element = self._get_product_card_element_by_index()
        decrement_button = card_element.find_element(AppiumBy.XPATH,
                                                     ".//*[contains(@resource-id, 'decrement_button')]")
        decrement_button.click()
