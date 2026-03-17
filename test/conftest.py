import json
import os
from pathlib import Path

import pytest


@pytest.fixture(name="env_config", scope="session")
def env_config():

    env = os.getenv("ENVIRONMENT", "intg")

    with open(Path.cwd() / f"{env}.json", "r") as file:
        env_config = json.load(file)

    return env_config


@pytest.fixture(name="setup_base_url", scope="session")
def setup_base_url(env_config):
    os.environ["USER_SERVICE_BASE_URL"] = env_config["service"]["user_service"]



