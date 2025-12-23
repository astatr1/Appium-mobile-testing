import logging
import os
from datetime import datetime
from framework.driver.appium_driver import AppiumDriver
from framework.driver.singleton import SingletonMeta
from framework.definitions import LOGS_PATH


class Logging(metaclass=SingletonMeta):

    __logger = None
    __logs_run_dir = None
    __screenshots_dir = None

    @classmethod
    def setup_run_directory(cls) -> str:
        run_timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        cls.__logs_run_dir = os.path.join(LOGS_PATH, run_timestamp)
        cls.__screenshots_dir = os.path.join(cls.__logs_run_dir, "screenshots")

        os.makedirs(cls.__screenshots_dir, exist_ok=True)
        return cls.__logs_run_dir

    @classmethod
    def setup_logger(cls):
        if cls.__logger is not None:
            return cls.__logger

        cls.setup_run_directory()

        cls.__logger = logging.getLogger("TestLogger")
        cls.__logger.setLevel(logging.DEBUG)

        log_format = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')

        log_filename = os.path.join(cls.__logs_run_dir, "test_run.log")
        file_handler = logging.FileHandler(log_filename, encoding='utf-8')
        file_handler.setFormatter(log_format)
        cls.__logger.addHandler(file_handler)

        console_handler = logging.StreamHandler()
        console_handler.setFormatter(log_format)
        cls.__logger.addHandler(console_handler)

        return cls.__logger

    @classmethod
    def log_step(cls, message: str,
                 step: int,
                 sub_step: int = None,
                 screenshot: bool = False):
        if cls.__logger is None:
            cls.setup_logger()

        if sub_step is not None:
            step_label = f"{step}-{sub_step}"
        else:
            step_label = step

        cls.__logger.info(f"Шаг {step_label}: {message}")

        if screenshot:
            try:
                screenshot_path = os.path.join(cls.__screenshots_dir, f"step_{step_label}.png")
                AppiumDriver().driver().save_screenshot(screenshot_path)
                cls.__logger.info(f"Скриншот сохранён: {screenshot_path}")
            except Exception as e:
                cls.__logger.error(f"Не удалось сделать скриншот на шаге {step_label}: {e}")

    @classmethod
    def debug_log(cls, message: str, screenshot: bool = False):
        if cls.__logger is None:
            cls.setup_logger()

        cls.__logger.debug(f"DEBUG: {message}")

        if screenshot:
            try:
                screenshot_path = os.path.join(cls.__screenshots_dir,
                    f"debug_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png")
                AppiumDriver().driver().save_screenshot(screenshot_path)
                cls.__logger.debug(f"Скриншот сохранён: {screenshot_path}")
            except Exception as e:
                cls.__logger.error(
                    f"Не удалось сделать скриншот при отладке ({message}): {e}")

    @classmethod
    def logger(cls):
        if cls.__logger is None:
            cls.setup_logger()
        return cls.__logger
