from pydantic import BaseModel


class TestDataModel(BaseModel):
    current_city: str
