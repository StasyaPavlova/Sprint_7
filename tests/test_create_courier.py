import pytest
import allure
from generators import generate_fake_courier
from methods.courier_methods import CourierMethods
from data import Message

@allure.feature('Создание курьера')
class TestCreateCourier:

    @allure.title('Успешное создание курьера')
    def test_create_courier_success(self, delete_courier):
        courier_data = generate_fake_courier()
        login = courier_data['login']
        password = courier_data['password']

        with allure.step('Отправить POST-запрос на создание курьера'):
            allure.attach(str(courier_data), name="Request", attachment_type=allure.attachment_type.JSON)
            response = CourierMethods.create_courier(courier_data)
            allure.attach(str(response.json()), name="Response", attachment_type=allure.attachment_type.JSON)

        with allure.step('Проверить, что статус-код 201 и возвращается {"ok": true}'):
            assert response.status_code == 201
            assert response.json() == {"ok": True}

        delete_courier.append((login, password))

    @pytest.mark.parametrize("missing_field", ["login", "password"])
    @allure.title('Нельзя создать курьера без обязательного поля')
    def test_create_courier_missing_required_field(self, missing_field):
        courier_data = generate_fake_courier()
        courier_data.pop(missing_field)

        with allure.step(f'Отправить POST-запрос без поля {missing_field}'):
            allure.attach(str(courier_data), name="Request", attachment_type=allure.attachment_type.JSON)
            response = CourierMethods.create_courier(courier_data)
            allure.attach(str(response.json()), name="Response", attachment_type=allure.attachment_type.JSON)

        with allure.step('Проверить, что статус-код 400 и правильное сообщение об ошибке'):
            assert response.status_code == 400
            assert Message.CREATE_COURIER_MISSING_FIELDS in response.json().get('message')

    @allure.title('Нельзя создать курьера с уже существующим логином')
    def test_create_courier_with_existing_login(self, create_and_delete_courier):
        login, password = create_and_delete_courier

        courier_data = {
            "login": login,
            "password": password,
            "firstName": "Test"
        }

        with allure.step('Повторно отправить запрос на создание курьера с существующим логином'):
            allure.attach(str(courier_data), name="Request", attachment_type=allure.attachment_type.JSON)
            response = CourierMethods.create_courier(courier_data)
            allure.attach(str(response.json()), name="Response", attachment_type=allure.attachment_type.JSON)

        with allure.step('Проверить, что статус-код 409 и сообщение об ошибке'):
            assert response.status_code == 409
            assert Message.CREATE_COURIER_ALREADY_EXISTS in response.json().get('message')
