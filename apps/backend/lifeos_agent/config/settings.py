from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_env: str = "development"
    # 经 LiteLLM 接入，默认 Claude
    default_model: str = "claude-sonnet-4-6"
    database_url: str = "mysql+asyncmy://lifeos:lifeos@127.0.0.1:3306/lifeos"
    autonomy_level: str = "CONFIRM_BEFORE"
    # 字段树定义（单一数据源）
    lifeos_schema_path: str = "configs/lifeos_schema.yaml"


settings = Settings()
