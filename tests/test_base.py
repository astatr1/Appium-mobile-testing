import time


class TestBase:
    def test_base(self, appium_driver):
        time.sleep(10)
        assert True
