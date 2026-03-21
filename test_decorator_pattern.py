import pytest
from typing import Any, Dict

from decorator_patter import (
    ConcreteComponent,
    JsonDecorator,
    YamlDecorator,
    CsvDecorator,
)

# ===== Фейковые данные =====

FAKE_DATA: Dict[str, Any] = {
    "Valute": {
        "USD": {"CharCode": "USD", "Name": "Dollar", "Value": 90.0},
        "EUR": {"CharCode": "EUR", "Name": "Euro", "Value": 100.0},
    }
}


class FakeResponse:
    def json(self) -> Dict[str, Any]:
        return FAKE_DATA


# ===== Фикстура для monkeypatch requests =====

@pytest.fixture(autouse=True)
def mock_requests(monkeypatch):
    import requests

    def fake_get(*args, **kwargs):
        return FakeResponse()

    monkeypatch.setattr(requests, "get", fake_get)


# =========================
# БАЗОВЫЙ КОМПОНЕНТ
# =========================

def test_concrete_component_returns_dict():
    component = ConcreteComponent()
    result = component.operation()

    assert isinstance(result, dict)
    assert "Valute" in result


def test_concrete_component_contains_valutes():
    component = ConcreteComponent()
    result = component.operation()

    assert "USD" in result["Valute"]


# =========================
# JSON DECORATOR
# =========================

def test_json_decorator_returns_string():
    component = JsonDecorator(ConcreteComponent())
    result = component.operation()

    assert isinstance(result, str)
    assert "USD" in result


def test_json_decorator_save_to_file(tmp_path):
    component = JsonDecorator(ConcreteComponent())
    file_path = tmp_path / "data.json"

    component.save_to_file(str(file_path))

    assert file_path.exists()
    content = file_path.read_text(encoding="utf-8")
    assert "USD" in content


# =========================
# YAML DECORATOR
# =========================

def test_yaml_decorator_returns_string():
    component = YamlDecorator(ConcreteComponent())
    result = component.operation()

    assert isinstance(result, str)
    assert "USD" in result


def test_yaml_decorator_save_to_file(tmp_path):
    component = YamlDecorator(ConcreteComponent())
    file_path = tmp_path / "data.yaml"

    component.save_to_file(str(file_path))

    assert file_path.exists()
    content = file_path.read_text(encoding="utf-8")
    assert "USD" in content


# =========================
# CSV DECORATOR
# =========================

def test_csv_decorator_returns_string():
    component = CsvDecorator(ConcreteComponent())
    result = component.operation()

    assert isinstance(result, str)
    assert "CharCode" in result
    assert "USD" in result


def test_csv_decorator_save_to_file(tmp_path):
    component = CsvDecorator(ConcreteComponent())
    file_path = tmp_path / "data.csv"

    component.save_to_file(str(file_path))

    assert file_path.exists()
    content = file_path.read_text(encoding="utf-8")
    assert "USD" in content