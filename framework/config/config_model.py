from pydantic import BaseModel


class ConfigModel(BaseModel):
    platform_name: str
    automation_name: str
    uri: str
