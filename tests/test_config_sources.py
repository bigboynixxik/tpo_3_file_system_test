from io import BytesIO
from sqlite3 import OperationalError
from unittest.mock import create_autospec, patch

import pytest
import requests

from src.config_sources import ConfigRepository, load_remote_config, load_saved_config


CONFIG_URL = "https://config.example.test/profiles/demo"
PROFILE_NAME = "demo"


def make_response(status: int, body: bytes) -> requests.Response:
    response = requests.Response()
    response.status_code = status
    response.url = CONFIG_URL
    response.encoding = "utf-8"
    response.raw = BytesIO(body)
    return response


def test_load_remote_config():
    """Проверяет данные из HTTP-ответа, адрес и таймаут запроса."""
    response = make_response(200, b'{"debug": true}')
    with patch("src.config_sources.requests.get", return_value=response) as get:
        config = load_remote_config(CONFIG_URL)

    assert config == {"debug": True}
    get.assert_called_once_with(CONFIG_URL, timeout=2)


def test_remote_config_api_error():
    """Ожидает HTTPError при ответе 503."""
    response = make_response(503, b'{"error": "service unavailable"}')
    with (
        patch("src.config_sources.requests.get", return_value=response),
        pytest.raises(requests.HTTPError) as error,
    ):
        load_remote_config(CONFIG_URL)

    assert error.value.response.status_code == 503


@pytest.mark.parametrize("error_type", [requests.Timeout, requests.ConnectionError])
def test_remote_config_transport_error(error_type):
    """Проверяет, что таймаут и сбой соединения доходят до вызывающего кода."""
    with (
        patch("src.config_sources.requests.get", side_effect=error_type),
        pytest.raises(error_type),
    ):
        load_remote_config(CONFIG_URL)


@pytest.fixture
def repository():
    return create_autospec(ConfigRepository, instance=True, spec_set=True)


def test_load_saved_config(repository):
    """Проверяет найденную конфигурацию и имя, переданное в репозиторий."""
    repository.find_by_name.return_value = {"debug": False}

    assert load_saved_config(PROFILE_NAME, repository) == {"debug": False}
    repository.find_by_name.assert_called_once_with(PROFILE_NAME)


def test_saved_config_not_found(repository):
    """Ожидает KeyError, если репозиторий вернул None."""
    repository.find_by_name.return_value = None

    with pytest.raises(KeyError) as error:
        load_saved_config(PROFILE_NAME, repository)

    assert error.value.args == (PROFILE_NAME,)


def test_saved_config_database_error(repository):
    """Проверяет, что загрузчик передаёт ошибку базы данных."""
    repository.find_by_name.side_effect = OperationalError("database is locked")

    with pytest.raises(OperationalError, match="database is locked"):
        load_saved_config(PROFILE_NAME, repository)
