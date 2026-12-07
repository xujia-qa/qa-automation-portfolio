import logging

import requests

BASE_URL = "http://127.0.0.1:5000"
TIMEOUT = 10

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)
logger = logging.getLogger("api")


class BaseApi:
    def __init__(self, base_url=BASE_URL, timeout=TIMEOUT):
        self.base_url = base_url
        self.timeout = timeout

    def request(self, method, path, **kwargs):
        url = self.base_url + path

        logger.info(f"→ {method} {url} | data={kwargs.get('json') or kwargs.get('params')}")
        resp = requests.request(method, url, timeout=self.timeout, **kwargs)
        logger.info(f"← {resp.status_code} | {resp.text[:200]}")

        return resp

    def get(self, path, **kwargs):
        return self.request("GET", path, **kwargs)

    def post(self, path, **kwargs):
        return self.request("POST", path, **kwargs)