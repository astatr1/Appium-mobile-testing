from appium.webdriver import WebElement
from selenium.common import TimeoutException, NoSuchElementException
from selenium.webdriver.support.wait import WebDriverWait
from framework.driver.appium_driver import AppiumDriver
from framework.utils.logging import Logging


class BaseElement:
    def __init__(self, locator, name):
        self.__locator = locator
        self.__name = name

    def _find_element(self, timeout=10) -> WebElement:
        try:
            return WebDriverWait(AppiumDriver().driver(), timeout).until(
                lambda driver: driver.find_element(*self.__locator)
            )
        except TimeoutException:
            raise TimeoutException(
                f"Элемент {self.__name} с локатором {self.__locator} не был найден за {timeout} секунд")

    def click(self):
        if self._find_element().is_displayed():
            self._find_element().click()
        else:
            raise NoSuchElementException(
                f"Элемент {self.__name} с локатором {self.__locator} не был найден")

    @staticmethod
    def _swipe_screen(direction="up"):
        size = AppiumDriver().driver().get_window_size()
        width, height = size['width'], size['height']
        if direction == "up":
            AppiumDriver().driver().swipe(width // 2, height * 0.8, width // 2,
                                          height * 0.2, 1000)
        elif direction == "down":
            AppiumDriver().driver().swipe(width // 2, height * 0.2, width // 2,
                                          height * 0.8, 1000)

    def is_displayed(self, timeout=5) -> bool:
        try:
            if timeout > 0:
                WebDriverWait(AppiumDriver().driver(), timeout).until(
                    lambda d: self._find_element().is_displayed()
                )
            else:
                return self._find_element().is_displayed()

            Logging.debug_log(f"Элемент {self.__name} отображается", True)
            return True
        except (TimeoutException, NoSuchElementException, Exception):
            Logging.debug_log(f"Элемент {self.__name} не отображается", True)
            return False

    def get_text(self) -> str:
        return self._find_element().text

    def get_attribute(self, attribute_name) -> str:
        return self._find_element().get_attribute(attribute_name)

    def get_visible_text(self) -> str:
        return self.get_text() if self.is_displayed() else None

    def scroll_to_element(self, max_swipes=10):
        if self.is_displayed():
            return self

        for _ in range(max_swipes):
            if self.is_displayed():
                return self
            self._swipe_screen("up")

        if not self.is_displayed():
            raise TimeoutException("Элемент не найден после скролла")
        return self
