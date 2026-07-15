import requests
from src.utils.config import Config

class APIClient:
    def __init__(self, base_url: str = Config.API_URL):
        self.base_url = base_url
        self.session = requests.Session()
        # Set default headers here if needed (e.g. Content-Type, Authorization)
        self.session.headers.update({"Content-Type": "application/json"})

    def get(self, endpoint: str, params=None, headers=None):
        url = f"{self.base_url.rstrip('/')}/{endpoint.lstrip('/')}"
        return self.session.get(url, params=params, headers=headers)

    def post(self, endpoint: str, json=None, data=None, headers=None):
        url = f"{self.base_url.rstrip('/')}/{endpoint.lstrip('/')}"
        return self.session.post(url, json=json, data=data, headers=headers)

    def put(self, endpoint: str, json=None, data=None, headers=None):
        url = f"{self.base_url.rstrip('/')}/{endpoint.lstrip('/')}"
        return self.session.put(url, json=json, data=data, headers=headers)

    def delete(self, endpoint: str, headers=None):
        url = f"{self.base_url.rstrip('/')}/{endpoint.lstrip('/')}"
        return self.session.delete(url, headers=headers)
