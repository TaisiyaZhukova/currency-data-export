# Экспорт валютных данных

Лабораторная работа по паттерну проектирования «Декоратор». Программа получает курсы валют из [API](https://www.cbr-xml-daily.ru/daily_json.js) и преобразует данные в форматы JSON, YAML и CSV.

## Реализация

- `ConcreteComponent` — получение данных из API.
- `Decorator` — базовый класс декораторов.
- `JsonDecorator`, `YamlDecorator`, `CsvDecorator` — преобразование данных и сохранение в файлы.

## Структура проекта

- `decorator_patter.py` — основной код программы.
- `test_decorator_pattern.py` — тесты.
- `requirements.txt` — зависимости.

## Установка и запуск

```bash
pip install -r requirements.txt
python decorator_patter.py
```

После запуска программа выводит данные в консоль и сохраняет их в файлы `data.json`, `data.yaml` и `data.csv`.

## Тестирование

```bash
python -m pytest
```

В проекте восемь тестов, которые проверяют получение, преобразование и сохранение данных. Для тестирования используется pytest, ответ API подменяется с помощью monkeypatch.
