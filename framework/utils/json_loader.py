import json
import os
from typing import Type, TypeVar


T = TypeVar('T', bound='BaseModel')


class JsonLoader:
    @staticmethod
    def load_json(file_path: str, model_class: Type[T]) -> T:
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"Загружаемый файл: {file_path} не найден")
        with open(file_path, 'r', encoding="utf-8") as file:
            data = json.load(file)
        return model_class(**data)
