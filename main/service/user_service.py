import requests

from main.utility.config_utils import ConfigUtils


class UserService:

    @staticmethod
    def create_user(create_user_request_body):
        create_user_endpoint = "/v2/user"

        return requests.post(ConfigUtils.get_user_service_base_url() + create_user_endpoint,
                             json=create_user_request_body)

    @staticmethod
    def update_user(update_user_request_body):
        update_user_endpoint = "/v2/user/{userName}"

        return requests.put(ConfigUtils.get_user_service_base_url() + update_user_endpoint.format(userName="string"),
                            json=update_user_request_body)

    @staticmethod
    def get_user(user_name):
        get_user_endpoint = "/v2/user/{userName}"

        return requests.get(ConfigUtils.get_user_service_base_url() + get_user_endpoint.format(userName=user_name))

    @staticmethod
    def delete_user(user_name):
        delete_user_endpoint = "/v2/user/{userName}"

        return requests.delete(ConfigUtils.get_user_service_base_url() + delete_user_endpoint.format(userName=user_name))
