import os


class ConfigUtils:

    @staticmethod
    def get_user_service_base_url():
        return os.getenv("USER_SERVICE_BASE_URL")