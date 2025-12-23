from framework.utils.logging import Logging
from integration.pages.accessories_and_services_page import \
    AccessoriesAndServicesPage
from integration.pages.cart_page import CartPage
from integration.pages.catalog_page import CatalogPage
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
        product_card_form_1 = CardInProductListForm(1)
        card_in_cart_form_1 = CardInCartListForm()

        Logging.log_step("[PREPARE] Приложение запущено после установки, стартовые экраны прокликаны. Корзина пуста", 0)
        if splash_page.is_first_launch(config_data.app_package):
            assert splash_page.is_first_launch(config_data.app_package)
            assert splash_page.is_page_opened(), "Первичная страница не открылась"
            current_city = splash_page.get_current_city()
            assert current_city == test_data.current_city, \
                "Текущий город не соответствует первоначальному"

            splash_page.click_confirm_current_city_button()
            assert login_page.is_page_opened(), "Страница авторизации не открылась"
            login_page.click_login_later_button()

            assert main_page.is_page_opened(), "Главная страница не открылась"
            Logging.log_step("Запуск приложения", 1, screenshot=True)
        else:
            assert main_page.is_page_opened(), "Главная страница не открылась"
            Logging.log_step("Запуск приложения", 1, screenshot=True)

        Logging.log_step("Нажать на иконку каталога в нижнем меню (список с лупой)", 2)
        main_page.bottom_navigation.click_catalog_button()
        assert catalog_page.is_page_opened(), "Страница каталога не открылась"

        Logging.log_step("Перейти в меню 'Аксессуары и услуги > Для мобильных устройств > Карты памяти'", 3)
        catalog_page.click_accessories_and_services_button()
        assert accessories_and_services_page.is_page_opened()
        accessories_and_services_page.click_mobile_devices_button()
        assert mobile_devices_page.is_page_opened()
        mobile_devices_page.click_memory_carts_button()
        assert memory_carts_page.is_page_opened(), \
            "Страница со списком Карт памяти не открылась"

        Logging.log_step("Открыть фильтры", 4)
        memory_carts_page.click_filter_button()
        assert memory_carts_page.filter.is_page_opened(), \
            "Фильтр не открылся"

        Logging.log_step(f"Выбор фильтра {test_data.filter_category}",
                         5, 1, True)
        (memory_carts_page.filter.click_filter_category_button(test_data.filter_category))
        Logging.log_step(F"Выбор фильтра с Объемом {test_data.memory_capacity}",
                         5, 2, True)
        (memory_carts_page.filter
         .click_capacity_checkbox(test_data.memory_capacity))
        Logging.log_step("Применить фильтр",
                         5, 3, True)
        memory_carts_page.filter.click_apply_button()
        Logging.log_step("Закрыть всплывающее окно с подсказкой",
                         5, 4, True)
        memory_carts_page.click_tooltip()
        assert memory_carts_page.is_page_opened(), \
            "Страница со списком Карт памяти не открылась"
        assert memory_carts_page.is_filter_applied(test_data.filter_category), \
            "Фильтр не применен или не отображается"

        Logging.log_step("Для первого товара в списке запомнить цену и название", 6, screenshot=True)
        product_title = product_card_form_1.get_product_title()
        product_price = product_card_form_1.get_product_price()

        Logging.log_step("Открыть карточку товара", 7)
        product_card_form_1.open_product_card()
        assert product_card_page.is_page_opened(), "Страница товара не открылась"

        assert product_card_page.get_product_card_title() in product_title, \
            "Не совпадают названия товаров"
        assert product_card_page.get_product_card_price() == product_price, \
            "Не совпадают цены товаров"

        Logging.log_step("Нажать кнопку 'Купить'", 8)
        product_card_page.click_buy_button()
        assert product_card_page.is_in_cart(), "Товар не добавлен в корзину"

        count_product_in_cart = (product_card_page.bottom_navigation
                                 .get_count_products_in_cart())
        assert count_product_in_cart == test_data.count_product_in_cart, \
            "Не совпадает количество товаров в корзине"

        Logging.log_step("Нажать на кнопку корзины в нижнем меню",
                         9, screenshot=True)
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

        Logging.log_step("Удалить товар1 из корзины",
                         10, 1, True)
        card_in_cart_form_1.click_decrement_product_button()
        assert cart_page.bottom_delete_confirmation.is_page_opened(), \
            "Форма подтверждения об удалении товара из корзины не появилось"

        Logging.log_step("Подтвердить удаление товара из корзины",
                         10, 2, True)
        cart_page.bottom_delete_confirmation.click_delete_button()
        assert cart_page.is_snackbar_displayed(), \
            "Не появилось уведомление об удалении товара из корзины"
        assert card_in_cart_form_1.is_product_card_not_displayed(), \
            "Товар не удален из корзины"

        assert cart_page.is_empty_cart_page(), "Корзина не пуста"
