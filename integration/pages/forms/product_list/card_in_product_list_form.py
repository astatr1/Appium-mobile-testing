from appium.webdriver.common.appiumby import AppiumBy
from framework.driver.appium_driver import AppiumDriver
from integration.pages.base_page import BasePage


def _get_product_card_locator_by_index(index: int):
    return (AppiumBy.XPATH,
            f"(//*[contains(@resource-id, 'product_list')]/*[@class='androidx.cardview.widget.CardView'])[{index}]")


class CardInProductListForm(BasePage):
    PRODUCT_CARD_FORM_NAME = "Карточка товара"
    uniq_product_card_form = (AppiumBy.XPATH, "//*[contains(@resource-id, 'product_list')]")

    def __init__(self, index: int):
        self.__index = index
        super().__init__(self.uniq_product_card_form, self.PRODUCT_CARD_FORM_NAME)

    def get_product_title(self) -> str:
        locator = _get_product_card_locator_by_index(self.__index)
        card_element = AppiumDriver().driver().find_element(*locator)
        title = card_element.find_element(AppiumBy.XPATH, ".//*[contains(@resource-id, 'product_title_text')]")

        return title.text

    def get_product_price(self) -> str:
        locator = _get_product_card_locator_by_index(self.__index)
        card_element = AppiumDriver().driver().find_element(*locator)
        title = card_element.find_element(AppiumBy.XPATH,
                                          ".//*[contains(@resource-id, 'current_price_text')]")
        raw_price = title.text
        return str(raw_price).replace(" ", "")[:-1]

    def open_product_card(self):
        locator = _get_product_card_locator_by_index(self.__index)
        card_element = AppiumDriver().driver().find_element(*locator)
        title = card_element.find_element(AppiumBy.XPATH,
                                          ".//*[contains(@resource-id, 'product_title_text')]")
        title.click()
