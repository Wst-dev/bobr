from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    db_name: str = "test"
    db_user: str = "test"
    db_password: str = "test"
    db_host: str = "test"
    db_port: int = 5535
    rabbitmq_url: str = "amqp://guest:guest@rabbitmq/"

    mode: bool = False

    class Config:
        case_sensitive = False
        env_prefix = ""

    @property
    def database_url(self) -> str:
        return f"postgresql+asyncpg://{self.db_user}:{self.db_password}@{self.db_host}:{self.db_port}/{self.db_name}"


settings = Settings()
