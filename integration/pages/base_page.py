from selenium.common import TimeoutException, NoSuchElementException
from selenium.webdriver.support.wait import WebDriverWait
from framework.driver.appium_driver import AppiumDriver
from selenium.webdriver.support import expected_conditions as EC


class BasePage:

    TIMEOUT_WAIT = 5

    def __init__(self, locator, name):
        self.__locator = locator
        self.__name = name

    def is_page_opened(self):
        try:
            WebDriverWait(AppiumDriver().driver(), self.TIMEOUT_WAIT).until(
                EC.visibility_of_element_located(self.__locator))
            return True
        except (TimeoutException, NoSuchElementException):
            return False
