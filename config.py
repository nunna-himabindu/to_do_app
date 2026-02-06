from pydantic_settings import BaseSettings
class Setting(BaseSettings):
    database_name:str
    database_password:str
    database_host:str
    database_user:str
    security_symbol:str
    algorithm:str
    acess_exprie_time:int
    class Config:
        env_file=".env"
setting=Setting()
