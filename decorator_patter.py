from abc import ABC, abstractmethod
from typing import Dict, Any
import requests
import json
import yaml
import csv


class Component(ABC):
    """
    Интерфейс компонента.
    """

    @abstractmethod
    def operation(self) -> Dict[str, Any]:
        """.....
        Возвращает данные о курсах валют.
        """
        pass


class ConcreteComponent(Component):
    """
    Получает курсы валют с API ЦБ РФ.
    """

    def operation(self) -> Dict[str, Any]:
        url = "https://www.cbr-xml-daily.ru/daily_json.js"
        response = requests.get(url)
        return response.json()


class Decorator(Component):
    """
    Базовый класс декоратора.
    """

    def __init__(self, component: Component) -> None:
        self._component = component

    @abstractmethod
    def operation(self) -> Any:
        pass


class JsonDecorator(Decorator):
    """
    Возвращает JSON-строку.
    """

    def operation(self) -> str:
        data = self._component.operation()
        return json.dumps(data, indent=4, ensure_ascii=False)

    def save_to_file(self, filename: str) -> None:
        with open(filename, "w", encoding="utf-8") as f:
            f.write(self.operation())


class YamlDecorator(Decorator):
    """
    Преобразует данные в YAML.
    """

    def operation(self) -> str:
        data = self._component.operation()
        return yaml.dump(data, allow_unicode=True)

    def save_to_file(self, filename: str) -> None:
        with open(filename, "w", encoding="utf-8") as f:
            f.write(self.operation())


class CsvDecorator(Decorator):
    """
    Преобразует данные в CSV (по валютам).
    """

    def operation(self) -> str:
        data = self._component.operation()

        valutes = data.get("Valute", {})

        rows = []
        for code, val in valutes.items():
            rows.append({
                "CharCode": val["CharCode"],
                "Name": val["Name"],
                "Value": val["Value"]
            })

        output = []
        header = ["CharCode", "Name", "Value"]
        output.append(",".join(header))

        for row in rows:
            output.append(f"{row['CharCode']},{row['Name']},{row['Value']}")

        return "\n".join(output)

    def save_to_file(self, filename: str) -> None:
        data = self._component.operation()
        valutes = data.get("Valute", {})

        with open(filename, "w", newline='', encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["CharCode", "Name", "Value"])

            for val in valutes.values():
                writer.writerow([
                    val["CharCode"],
                    val["Name"],
                    val["Value"]
                ])


# ===== CLIENT CODE =====

def client_code(component: Component) -> None:
    print(component.operation())


if __name__ == "__main__":
    base = ConcreteComponent()

    print("=== JSON ===")
    json_decorator = JsonDecorator(base)
    print(json_decorator.operation())

    print("\n=== YAML ===")
    yaml_decorator = YamlDecorator(base)
    print(yaml_decorator.operation())

    print("\n=== CSV ===")
    csv_decorator = CsvDecorator(base)
    print(csv_decorator.operation())

    # сохранение
    json_decorator.save_to_file("data.json")
    yaml_decorator.save_to_file("data.yaml")
    csv_decorator.save_to_file("data.csv")