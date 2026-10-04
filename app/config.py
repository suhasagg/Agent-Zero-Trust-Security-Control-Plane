from pydantic_settings import BaseSettings,SettingsConfigDict
class Settings(BaseSettings):
    database_url:str="postgresql+asyncpg://postgres:postgres@localhost:5432/zerotrust"
    api_key:str="change-me"; issuer:str="agent-zero-trust"; capability_ttl_seconds:int=300
    max_delegation_depth:int=5; policy_version:str="zt-2026-10-04"
    model_config=SettingsConfigDict(env_file=".env",extra="ignore")
settings=Settings()
