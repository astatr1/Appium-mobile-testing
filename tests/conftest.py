import pytest
from framework.config.config_model import ConfigModel
from framework.driver.appium_driver import AppiumDriver
from framework.difinitions import CONFIG_PATH
from framework.utils.json_loader import JsonLoader


@pytest.fixture(scope="session")
def config_data():

    data = JsonLoader.load_json(CONFIG_PATH, ConfigModel)
    yield data


@pytest.fixture(scope="function")
def appium_driver(config_data):
    AppiumDriver().driver(config_data)

    yield

    AppiumDriver().quit()
