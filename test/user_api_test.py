import pytest

from main.helper.user_api_helper import UserApiHelper
from main.model.response import UserResponse


@pytest.mark.user_api
class TestUserApi:

    @pytest.mark.crete_user
    @pytest.mark.parametrize("user_name", ["prem", "kumar"])
    def test_create_user(self, setup_base_url, user_name):
        response = UserApiHelper.create_user(user_name)
        print(response.request)
        assert response.status_code == 200

        user_response = UserResponse.model_validate(response.json())
        assert user_response.code == 200
        assert user_response.type == 'unknown'
        assert user_response.message == '1'

    @pytest.mark.update_user
    @pytest.mark.parametrize("user_name", ["prem", "kumar"])
    def test_update_user(self, setup_base_url, user_name):
        response = UserApiHelper.update_user("string")
        print(response.request.body)
        assert response.status_code == 200

    @pytest.mark.get_user
    @pytest.mark.parametrize("user_name", ["prem", "kumar"])
    def test_get_user(self, setup_base_url, user_name):
        response = UserApiHelper.get_user(user_name)
        print(response.json())
        assert response.status_code == 200

    @pytest.mark.delete_user
    @pytest.mark.parametrize("user_name", ["prem", "kumar"])
    def test_delete_user(self, setup_base_url, user_name):
        response = UserApiHelper.delete_user(user_name)
        print(response.json())
        assert response.status_code == 200


