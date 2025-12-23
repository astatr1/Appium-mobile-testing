import pytest
from framework.models.config_model import ConfigModel
from framework.driver.appium_driver import AppiumDriver
from framework.definitions import CONFIG_PATH, TEST_DATA_PATH
from framework.utils.app_utils import AppUtils
from framework.utils.json_loader import JsonLoader
from integration.models.test_data_model import TestDataModel


@pytest.fixture(scope="session")
def config_data():
    data = JsonLoader.load_json(CONFIG_PATH, ConfigModel)
    yield data


@pytest.fixture(scope="session")
def test_data():
    data = JsonLoader.load_json(TEST_DATA_PATH, TestDataModel)
    yield data


@pytest.fixture(scope="function")
def appium_driver(config_data: ConfigModel):
    AppiumDriver().driver(config_data)

    yield

    AppUtils.close_current_app()
    AppiumDriver().quit()
