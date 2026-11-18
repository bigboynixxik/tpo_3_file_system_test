# Практическая работа № 4. Мокирование

Вариант 4 посвящён загрузке конфигурации из JSON-файла. В проект также включены два коротких примера для общих пунктов задания о мокировании HTTP и репозитория.

## Запуск тестов

Команды выполняются из корня проекта. Проверено на Python 3.13.1, pytest 8.3.3 и requests 2.32.3.

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest tests/ -v
```

Если окружение с зависимостями уже настроено, достаточно последней команды. Для запуска только тестов варианта укажите `tests/test_service.py` вместо `tests/`.

## Структура

- [src/service.py](src/service.py) — загрузчик конфигурации из задания.
- [tests/test_service.py](tests/test_service.py) — успешное чтение, отсутствие файла, ошибка доступа и некорректный JSON.
- [src/config_sources.py](src/config_sources.py) и [tests/test_config_sources.py](tests/test_config_sources.py) — примеры с HTTP и репозиторием.
- [report.md](report.md) — анализ подхода и ответы на контрольные вопросы.
