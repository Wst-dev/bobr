from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    db_name: str = "test"
    db_user: str = "test"
    db_password: str = "test"
    db_host: str = "test"
    db_port: int = 5535
    rabbitmq_url: str = "amqp://guest:guest@127.0.0.1/"

    mode: bool = False

    @property
    def database_url(self) -> str:
        return f"postgresql+asyncpg://{self.db_user}:{self.db_password}@{self.db_host}:{self.db_port}/{self.db_name}"


settings = Settings()
