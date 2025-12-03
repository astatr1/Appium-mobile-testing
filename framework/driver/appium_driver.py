from appium import webdriver
from appium.options.android import UiAutomator2Options
from framework.config.config_model import ConfigModel
from framework.driver.singleton import SingletonMeta


class AppiumDriver(metaclass=SingletonMeta):
    def __init__(self):
        self.__driver = None

    def driver(self, appium_config: ConfigModel = None):
        if self.__driver is None:
            if appium_config is None:
                raise ValueError(
                    "Модель конфигурации appium должна "
                    "быть передана при первой инициализации")

            appium_options = UiAutomator2Options()
            appium_options.set_capability("platformName",
                                          appium_config.platform_name)
            appium_options.set_capability("automationName",
                                          appium_config.automation_name)

            self.__driver = webdriver.Remote(command_executor=appium_config.uri,
                                             options=appium_options)
            return self.__driver

    def quit(self):
        if self.__driver is not None:
            try:
                self.__driver.quit()
            except Exception as e:
                print(f"Ошибка при закрытии драйвера: {e}")
            finally:
                self.__driver = None
        SingletonMeta.clear_instance(AppiumDriver)
