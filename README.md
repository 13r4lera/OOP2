# Лабораторная работа № 2: ООП в Python

Папки `1` и `2` сохранены по заданию. Поскольку их имена начинаются с цифры,
импорт в тестах выполняется через `importlib.import_module()`.

## Установка

Из корневой папки проекта:

```powershell
uv sync --group test
uv run --no-sync pre-commit install
```

Команда `uv sync` может создать `uv.lock`, он исключен из Git с помощью `.gitignore`.

## Запуск заданий

```powershell
uv run --no-sync python src/tasks/1/main1.py
uv run --no-sync python src/tasks/2/main2.py
```

## Проверки

```powershell
uv run --no-sync --group test python -m pytest -v
uv run --no-sync ruff check src/tasks tests
uv run --no-sync flake8 src/tasks tests
uv run --no-sync pre-commit run --all-files
```