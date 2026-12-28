# pytest-dotted

`pytest-dotted` — плагин для pytest. Он собирает тесты из файлов с именами вида
`example.test.py`. Такие файлы можно хранить в одном Python-пакете с исходным кодом.

## Установка и настройка

1. Установите плагин в тестовое окружение.

    ```sh
    uv add --dev pytest-dotted
    ```

    Для pip используйте `python -m pip install pytest-dotted`.

2. Добавьте настройки в `pyproject.toml`:

    ```toml
    [tool.pytest.ini_options]
    addopts = "-p pytest_dotted"
    python_files = ["*.test.py"]
    ```

    Если вы используете `pytest.ini`, добавьте настройки в него:

    ```ini
    [pytest]
    addopts = -p pytest_dotted
    python_files = *.test.py
    ```

    Если `addopts` уже задан, допишите к нему `-p pytest_dotted`.
    Чтобы также собирать файлы вида `test_example.py`, добавьте `test_*.py`
    в `python_files`. Для файлов вида `example_test.py` добавьте `*_test.py`.

3. Убедитесь, что Python может импортировать ваш пакет. При структуре `src`
   установите пакет в тестовое окружение или добавьте `pythonpath = ["src"]`
   в таблицу TOML (`pythonpath = src` в `pytest.ini`).

## Запуск теста

1. Создайте каталог с этими файлами. Оставьте `__init__.py` пустым.

    ```text
    sample/
      __init__.py
      example.py
      example.test.py
    ```

2. Добавьте этот код в `sample/example.py`:

    ```python
    VALUE = 42
    ```

3. Добавьте этот код в `sample/example.test.py`:

    ```python
    from .example import VALUE


    def test_value():
        assert VALUE == 42
    ```

4. Запустите pytest из каталога, где находятся `sample` и файл конфигурации.

    ```sh
    python -m pytest
    ```

    pytest сообщит, что один тест прошёл.

## Как плагин загружает тестовый файл

Плагин даёт файлу теста отдельное имя для импорта внутри того же пакета.
Python не подменяет исходный модуль тестовым.

## Ограничения

- Используйте Python 3.12 или новее и pytest 9. Тесты плагина также проверяют работу с pytest-xdist.
- Используйте обычные пакеты с `__init__.py` в каждом каталоге пакета.
  Плагин не поддерживает namespace-пакеты.
- Плагин не меняет шаблоны имён файлов pytest и не включается автоматически.
- Загрузчик не использует механизм assertion rewriting pytest для `*.test.py`.
  При сбое `assert` в таком файле вывод может содержать меньше информации.
  Это ограничение не относится к стандартным тестовым файлам.
