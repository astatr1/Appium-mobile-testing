from integration.pages.accessories_and_services_page import \
    AccessoriesAndServicesPage
from integration.pages.cart_page import CartPage
from integration.pages.catalog_page import CatalogPage
from integration.pages.forms.permission_message_form import \
    PermissionMessageForm
from integration.pages.forms.product_list.card_in_cart_list_form import \
    CardInCartListForm
from integration.pages.forms.product_list.card_in_product_list_form import \
    CardInProductListForm
from integration.pages.login_page import LoginPage
from integration.pages.main_page import MainPage
from integration.pages.memory_carts_page import MemoryCartsPage
from integration.pages.mobile_devices_page import MobileDevicesPage
from integration.pages.product_card_page import ProductCardPage
from integration.pages.splash_page import SplashPage


class TestAddProductToBasket:
    def test_add_product_to_basket(self, appium_driver, config_data, test_data):
        splash_page = SplashPage()
        login_page = LoginPage()
        main_page = MainPage()
        catalog_page = CatalogPage()
        accessories_and_services_page = AccessoriesAndServicesPage()
        mobile_devices_page = MobileDevicesPage()
        memory_carts_page = MemoryCartsPage()
        product_card_page = ProductCardPage()
        cart_page = CartPage()
        notification_form = PermissionMessageForm()
        product_card_form_1 = CardInProductListForm(1)
        card_in_cart_form_1 = CardInCartListForm()

        if splash_page.is_first_launch(config_data.app_package):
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
        else:
            assert main_page.is_page_opened(), "Главная страница не открылась"

        main_page.bottom_navigation.click_catalog_button()
        assert catalog_page.is_page_opened(), "Страница каталога не открылась"

        catalog_page.click_accessories_and_services_button()
        accessories_and_services_page.click_mobile_devices_button()
        mobile_devices_page.click_memory_carts_button()
        assert memory_carts_page.is_page_opened(), \
            "Страница со списком Карт памяти не открылась"
        memory_carts_page.click_filter_button()
        assert memory_carts_page.filter.is_page_opened(), \
            "Фильтр не открылся"
        (memory_carts_page.filter.click_filter_category_button(test_data.filter_category))
        (memory_carts_page.filter
         .click_capacity_checkbox(test_data.memory_capacity))
        memory_carts_page.filter.click_apply_button()
        memory_carts_page.click_tooltip()
        assert memory_carts_page.is_page_opened(), \
            "Страница со списком Карт памяти не открылась"
        assert memory_carts_page.is_filter_applied(test_data.filter_category), \
            "Фильтр не применен или не отображается"
        product_title = product_card_form_1.get_product_title()
        product_price = product_card_form_1.get_product_price()

        product_card_form_1.open_product_card()
        assert product_card_page.is_page_opened(), "Страница товара не открылась"

        assert product_card_page.get_product_card_title() in product_title, \
            "Не совпадают названия товаров"
        assert product_card_page.get_product_card_price() == product_price, \
            "Не совпадают цены товаров"

        product_card_page.click_buy_button()
        assert product_card_page.is_in_cart(), "Товар не добавлен в корзину"

        count_product_in_cart = (product_card_page.bottom_navigation
                                 .get_count_products_in_cart())
        assert count_product_in_cart == test_data.count_product_in_cart, \
            "Не совпадает количество товаров в корзине"

        product_card_page.bottom_navigation.click_cart_button()
        assert cart_page.is_page_opened(), "Страница корзины не открылась"

        assert card_in_cart_form_1.is_page_opened(), \
            "Карточка товара не отображается в корзине"
        assert card_in_cart_form_1.get_product_title() in product_title, \
            "Не совпадают названия товаров"
        assert card_in_cart_form_1.get_product_price() == product_price, \
            "Не совпадают цены товаров"
        assert cart_page.get_total_sum() == product_price, \
            "Не совпадают сумма товара 1 и общая сумма корзины"

        card_in_cart_form_1.click_decrement_product_button()
        assert cart_page.bottom_delete_confirmation.is_page_opened(), \
            "Форма подтверждения об удалении товара из корзины не появилось"

        cart_page.bottom_delete_confirmation.click_delete_button()
        assert cart_page.is_snackbar_displayed(), \
            "Не появилось уведомление об удалении товара из корзины"
        assert card_in_cart_form_1.is_product_card_not_displayed(), \
            "Товар не удален из корзины"

        assert cart_page.is_empty_cart_page(), "Корзина не пуста"
