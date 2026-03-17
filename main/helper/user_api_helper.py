import json

from main.model.user import User
from main.service.user_service import UserService


class UserApiHelper:

    @staticmethod
    def create_user(user_name):

        create_user_request_body = User(id=1, username=user_name, firstName='prem', lastName='kumar',
                                        email='prem@gmail.com', phone='8888888888', password='pass', userStatus=1)
        return UserService.create_user(create_user_request_body.model_dump())

    @staticmethod
    def update_user(user_name):

        update_user_request_body = User(id=1, username=user_name, firstName='prem', lastName='kumar',
                                        email='prem@gmail.com', phone='8888888888', password='pass', userStatus=1)
        return UserService.update_user(update_user_request_body.model_dump())

    @staticmethod
    def get_user(user_name):

        return UserService.get_user(user_name)

    @staticmethod
    def delete_user(user_name):

        return UserService.delete_user(user_name)
