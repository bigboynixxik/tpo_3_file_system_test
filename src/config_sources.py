from typing import Protocol

import requests


class ConfigRepository(Protocol):
    def find_by_name(self, name: str) -> dict | None:
        ...


def load_remote_config(url: str) -> dict:
    response = requests.get(url, timeout=2)
    response.raise_for_status()
    return response.json()


def load_saved_config(name: str, repository: ConfigRepository) -> dict:
    config = repository.find_by_name(name)
    if config is None:
        raise KeyError(name)
    return config
