from pydantic import BaseModel


class TestDataModel(BaseModel):
    current_city: str
    filter_category: str
    memory_capacity: int
    product_position: int
    count_product_in_cart: int
    second_app_package: str
