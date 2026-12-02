from json import JSONDecodeError
from unittest.mock import mock_open, patch

import pytest

from src.service import ConfigLoader


CONFIG_PATH = "config.json"


def test_load_success():
    """Проверяет чтение JSON и параметры открытия файла."""
    opener = mock_open(read_data='{"debug": true, "retries": 3}')
    with (
        patch("src.service.os.path.exists", return_value=True) as exists,
        patch("src.service.open", opener, create=True),
    ):
        config = ConfigLoader().load(CONFIG_PATH)

    assert config == {"debug": True, "retries": 3}
    exists.assert_called_once_with(CONFIG_PATH)
    opener.assert_called_once_with(CONFIG_PATH, "r")


def test_file_not_found():
    """Ожидает FileNotFoundError без попытки открыть файл."""
    opener = mock_open()
    with (
        patch("src.service.os.path.exists", return_value=False),
        patch("src.service.open", opener, create=True),
        pytest.raises(FileNotFoundError, match=CONFIG_PATH),
    ):
        ConfigLoader().load(CONFIG_PATH)

    opener.assert_not_called()


def test_file_is_not_readable():
    """Ожидает PermissionError при отказе в доступе."""
    opener = mock_open()
    opener.side_effect = PermissionError("Access denied")
    with (
        patch("src.service.os.path.exists", return_value=True),
        patch("src.service.open", opener, create=True),
        pytest.raises(PermissionError, match="Access denied"),
    ):
        ConfigLoader().load(CONFIG_PATH)


def test_invalid_json():
    """Ожидает JSONDecodeError при чтении повреждённого JSON."""
    opener = mock_open(read_data='{"debug": }')
    with (
        patch("src.service.os.path.exists", return_value=True),
        patch("src.service.open", opener, create=True),
        pytest.raises(JSONDecodeError),
    ):
        ConfigLoader().load(CONFIG_PATH)
