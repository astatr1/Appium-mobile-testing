from framework.driver.appium_driver import AppiumDriver


class BaseElement:
    def __init__(self, locator, name):
        self.__locator = locator
        self.__name = name

    def click(self):
        self._find_element().click()

    def _find_element(self):
        return AppiumDriver().driver().find_element(*self.__locator)

    def is_displayed(self) -> bool:
        return self._find_element().is_displayed()

    def get_text(self) -> str:
        return self._find_element().text

    def get_visible_text(self) -> str:
        return self.get_text() if self.is_displayed() else None
