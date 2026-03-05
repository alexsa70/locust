from locust import HttpUser, between
from src.auth import authenticate
from src.config import logger


class BaseUser(HttpUser):
    abstract = True
    wait_time = between(1, 3)

    def on_start(self):
        authenticate(self.client)

    def check_response(self, response, name):
        if response.status_code != 200:
            response.failure(f"{name} failed: {response.status_code}")
            logger.error(f"{name} failed: {response.status_code}")
        else:
            response.success()
            logger.info(f"{name} OK: {response.status_code}")
