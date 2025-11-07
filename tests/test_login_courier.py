import pytest
import allure
from generators import generate_fake_courier
from methods.courier_methods import CourierMethods
from data import Message, TestData


@allure.feature('Логин курьера')
class TestLoginCourier:

    @allure.title('Успешная авторизация курьера')
    def test_login_courier_success(self, create_and_delete_courier):
        login, password = create_and_delete_courier

        with allure.step('Отправить POST-запрос на авторизацию курьера'):
            response = CourierMethods.login_courier(login, password)
            allure.attach(str(response.json()), name="Response", attachment_type=allure.attachment_type.JSON)

        with allure.step('Проверить, что статус-код 200 и возвращается id'):
            assert response.status_code == 200
            assert 'id' in response.json()
            assert isinstance(response.json()['id'], int)

    @pytest.mark.parametrize("login,password", [
        ("", "any_pass"),
        ("any_login", "")
    ])
    @allure.title('Нельзя авторизоваться без обязательного поля')
    def test_login_missing_fields(self, login, password, create_and_delete_courier):
        # Создаём курьера через фикстуру, но не используем его данные
        create_and_delete_courier  

        with allure.step('Отправить POST-запрос на авторизацию'):
            response = CourierMethods.login_courier(login, password)
            allure.attach(str(response.json()), name="Response", attachment_type=allure.attachment_type.JSON)

        with allure.step('Проверить статус и сообщение об ошибке'):
            assert response.status_code == 400
            assert response.json()['message'] == Message.LOGIN_COURIER_MISSING_FIELDS

    @allure.title('Нельзя авторизоваться с несуществующим логином или паролем')
    @pytest.mark.parametrize("login,password", [
        (TestData.NONEXISTENT_LOGIN, "any_pass"),
        ("any_login", TestData.NONEXISTENT_PASSWORD)
    ])
    def test_login_invalid_credentials(self, login, password):
        with allure.step('Отправить POST-запрос на авторизацию с неверными данными'):
            response = CourierMethods.login_courier(login, password)
            allure.attach(str(response.json()), name="Response", attachment_type=allure.attachment_type.JSON)

        with allure.step('Проверить, что возвращается ошибка 404 и корректное сообщение'):
            assert response.status_code == 404
            assert response.json()['message'] == Message.LOGIN_COURIER_NOT_FOUND
