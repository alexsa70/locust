from locust import events
from src.config import MAX_REQUESTS, logger

request_count = 0
_environment = None


@events.init.add_listener
def on_locust_init(environment, **kwargs):
    global _environment
    _environment = environment


@events.request.add_listener
def on_request(request_type, name, response_time, response_length, exception, **kwargs):
    global request_count
    request_count += 1
    if MAX_REQUESTS and request_count >= MAX_REQUESTS:
        logger.info(f"Reached {MAX_REQUESTS} requests, stopping...")
        if _environment and _environment.runner:
            _environment.runner.quit()
