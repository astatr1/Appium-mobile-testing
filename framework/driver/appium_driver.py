from appium import webdriver
from appium.options.android import UiAutomator2Options
from framework.models.config_model import ConfigModel
from framework.driver.singleton import SingletonMeta


class AppiumDriver(metaclass=SingletonMeta):
    def __init__(self):
        self.__driver = None
        self.__config = None

    def driver(self, appium_config: ConfigModel = None):
        if self.__driver is None:
            if appium_config is None:
                raise ValueError(
                    "Модель конфигурации appium должна "
                    "быть передана при первой инициализации")

            self.__config = appium_config
            options = UiAutomator2Options()
            options.platform_name = self.__config.platform_name
            options.automation_name = self.__config.automation_name
            options.app_package = self.__config.app_package
            options.auto_accept_alerts = self.__config.auto_accept_alerts
            options.auto_grant_permissions = (
                self.__config.auto_grant_permissions)

            self.__driver = webdriver.Remote(command_executor=self.__config.uri,
                                             options=options)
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
