# Практическая работа № 4. Мокирование

Вариант 4 — загрузка настроек из JSON-файла. В тестах подменил проверку наличия файла и его открытие. Проверил чтение корректного JSON. Отдельно проверил, что загрузчик выдаёт нужную ошибку, если файла нет, его нельзя открыть или JSON повреждён. Файловые тесты лежат в [tests/test_service.py](tests/test_service.py).

Для общих пунктов задания добавил примеры с HTTP-запросом и поиском конфигурации в репозитории. Они лежат в [tests/test_config_sources.py](tests/test_config_sources.py). Разбор и ответы на контрольные вопросы — в [report.md](report.md).

## Запуск тестов

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

```powershell
.\.venv\Scripts\python.exe -m pytest tests/ -v
```
