from framework.driver.appium_driver import AppiumDriver


class AppUtils:
    @staticmethod
    def launch_app(package: str):
        if not AppUtils.is_app_running(package):
            AppiumDriver().driver().activate_app(f"{package}")
        else:
            AppUtils.switch_to_app(package)

    @staticmethod
    def switch_to_app(package: str):
        AppiumDriver().driver().activate_app(f"{package}")

    @staticmethod
    def close_current_app():
        current_package = AppiumDriver().driver().current_package
        if current_package:
            AppiumDriver().driver().terminate_app(current_package)

    @staticmethod
    def is_app_running(package: str) -> bool:
        return (AppiumDriver().driver().is_app_installed(package)
                and AppiumDriver().driver().query_app_state(package) > 0)
