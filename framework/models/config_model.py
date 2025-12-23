from pydantic import BaseModel


class ConfigModel(BaseModel):
    platform_name: str
    automation_name: str
    app_package: str
    uri: str
    auto_accept_alerts: bool
    auto_grant_permissions: bool
