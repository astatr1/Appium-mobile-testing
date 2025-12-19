from integration.pages.cart_page import CartPage
from integration.pages.favorites_page import FavoritesPage
from integration.pages.forms.permission_message_form import \
    PermissionMessageForm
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
        notification_form = PermissionMessageForm()

        assert splash_page.is_first_launch(config_data.app_package)
        assert splash_page.is_page_opened(), "Первичная страница не открылась"
        current_city = splash_page.get_current_city()
        assert current_city == test_data.current_city, \
            "Текущий город не соответствует первоначальному"

        splash_page.click_confirm_current_city_button()
        assert login_page.is_page_opened(), "Страница авторизации не открылась"
        login_page.click_login_later_button()

        assert notification_form.is_page_opened(), \
            "Форма уведомлений не открылась"
        notification_form.click_allow_button()
        assert main_page.is_page_opened(), "Главная страница не открылась"
        assert current_city == main_page.get_current_city(), \
            "Текущий город на Главной странице не соответствует первоначальному"

        main_page.bottom_navigation.click_cart_button()
        assert cart_page.is_page_opened(), "Страница корзины не открылась"
        assert cart_page.is_empty_cart_page(), "Корзина не пустая"
        assert cart_page.is_catalog_button_displayed(), \
            "Кнопка Перейти в каталог не отображается"
        cart_page.bottom_navigation.click_profile_button()
        assert profile_page.is_page_opened(), "Страница профиля не открылась"
        assert profile_page.login_button_is_displayed(), \
            "Кнопка Войти не отображается"
        assert current_city == profile_page.get_current_city(), \
            "Текущий город в профиле не соответствует первоначальному"
        profile_page.click_favorites_button()

        assert favorites_page.is_page_opened(), \
            "Страница избранного не открылась"
        assert favorites_page.is_empty_favorites(), "Избранное не пустое"
        assert favorites_page.is_login_button_displayed(), \
            "Кнопка Войти в профиль не отображается"
        assert favorites_page.is_catalog_button_displayed(), \
            "Кнопка Перейти в каталог не отображается"
