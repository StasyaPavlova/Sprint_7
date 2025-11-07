import pytest
import allure
from methods.order_methods import OrderMethods

@allure.feature('Список заказов')
class TestGetOrders:

    @allure.title('Получение списка всех заказов')
    def test_get_order_list_success(self):
        with allure.step('Отправить GET-запрос, чтобы получить список заказов'):
            response = OrderMethods.get_orders()
            allure.attach(str(response.json()), name="Response", attachment_type=allure.attachment_type.JSON)

        with allure.step('Проверить статус и структуру ответа'):
            assert response.status_code == 200
            assert 'orders' in response.json()
            assert isinstance(response.json()['orders'], list)
