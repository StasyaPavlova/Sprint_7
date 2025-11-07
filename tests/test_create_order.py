import pytest
import allure
from methods.order_methods import OrderMethods
from helper import modify_order_data

@allure.feature('Создание заказа')
class TestCreateOrder:

    @allure.title('Создание заказа с разным цветом самоката')
    @pytest.mark.parametrize('color', [["BLACK"], ["GREY"], ["BLACK", "GREY"], []])
    def test_create_order_with_different_colors_success(self, color):
        with allure.step('Создать заказ с указанным цветом'):
            order_body = modify_order_data('color', color)
            allure.attach(str(order_body), name="Request", attachment_type=allure.attachment_type.JSON)

        with allure.step('Отправить POST-запрос на создание заказа'):
            response = OrderMethods.create_order(order_body)
            allure.attach(str(response.json()), name="Response", attachment_type=allure.attachment_type.JSON)

        with allure.step('Проверить статус и наличие track'):
            assert response.status_code == 201
            assert 'track' in response.json()
            assert isinstance(response.json()['track'], int)
