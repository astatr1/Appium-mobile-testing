from selenium.common import TimeoutException, NoSuchElementException
from selenium.webdriver.support.wait import WebDriverWait
from framework.driver.appium_driver import AppiumDriver
from selenium.webdriver.support import expected_conditions as EC
from framework.utils.logging import Logging


class BasePage:

    TIMEOUT_WAIT = 5

    def __init__(self, locator, name):
        self.__locator = locator
        self.__name = name

    def is_page_opened(self):
        try:
            WebDriverWait(AppiumDriver().driver(), self.TIMEOUT_WAIT).until(
                EC.visibility_of_element_located(self.__locator))
            Logging.debug_log(f"Страница {self.__name} открыта",True)
            return True
        except (TimeoutException, NoSuchElementException):
            Logging.debug_log(f"Страница {self.__name} не открыта", True)
            return False
