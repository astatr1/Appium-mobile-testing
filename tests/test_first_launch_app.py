from framework.utils.app_utils import AppUtils
from framework.utils.logging import Logging
from integration.pages.cart_page import CartPage
from integration.pages.favorites_page import FavoritesPage
from integration.pages.login_page import LoginPage
from integration.pages.main_page import MainPage
from integration.pages.profile_page import ProfilePage
from integration.pages.splash_page import SplashPage


class TestFirstLaunchApp:
    def test_first_launch_app(self, appium_driver, config_data, test_data):
        splash_page = SplashPage()
        login_page = LoginPage()
        main_page = MainPage()
        cart_page = CartPage()
        profile_page = ProfilePage()
        favorites_page = FavoritesPage()

        Logging.log_step("Запуск приложения", 1, screenshot=False)
        assert splash_page.is_first_launch(config_data.app_package)
        assert splash_page.is_page_opened(), "Первичная страница не открылась"

        Logging.log_step("Запомнить указанный город, подтвердить выбор города",
                         2, screenshot=True)
        current_city = splash_page.get_current_city()
        assert current_city == test_data.current_city, \
            "Текущий город не соответствует первоначальному"
        splash_page.click_confirm_current_city_button()
        assert login_page.is_page_opened(), "Страница авторизации не открылась"

        Logging.log_step("Нажать 'Войти позже'", 3, screenshot=True)
        login_page.click_login_later_button()

        Logging.log_step("Разрешить отправку уведомлений, обрабатывается автоматически",
                         4, screenshot=True)
        assert main_page.is_page_opened(), "Главная страница не открылась"
        assert current_city == main_page.get_current_city(), \
            "Текущий город на Главной странице не соответствует первоначальному"

        Logging.log_step("Запуск и переключение на второе приложение", 5, screenshot=True)
        AppUtils.switch_to_app(test_data.second_app_package)
        assert AppUtils.is_app_running(test_data.second_app_package), \
            "Второе приложение не запустилось"

        Logging.log_step("Возврат в первое приложение", 6, screenshot=True)
        AppUtils.switch_to_app(config_data.app_package)
        assert main_page.is_page_opened(), "Главная страница не открылась"

        Logging.log_step("Нажать на иконку с корзиной в нижнем меню", 7, screenshot=True)
        main_page.bottom_navigation.click_cart_button()
        assert cart_page.is_page_opened(), "Страница корзины не открылась"
        assert cart_page.is_empty_cart_page(), "Корзина не пустая"
        assert cart_page.is_catalog_button_displayed(), \
            "Кнопка Перейти в каталог не отображается"

        Logging.log_step("Перейти в профиль", 8, screenshot=True)
        cart_page.bottom_navigation.click_profile_button()
        assert profile_page.is_page_opened(), "Страница профиля не открылась"
        assert profile_page.login_button_is_displayed(), \
            "Кнопка Войти не отображается"
        assert current_city == profile_page.get_current_city(), \
            "Текущий город в профиле не соответствует первоначальному"

        Logging.log_step("Перейти в избранное", 9, screenshot=True)
        profile_page.click_favorites_button()
        assert favorites_page.is_page_opened(), \
            "Страница избранного не открылась"
        assert favorites_page.is_empty_favorites(), "Избранное не пустое"
        assert favorites_page.is_login_button_displayed(), \
            "Кнопка Войти в профиль не отображается"
        assert favorites_page.is_catalog_button_displayed(), \
            "Кнопка Перейти в каталог не отображается"
