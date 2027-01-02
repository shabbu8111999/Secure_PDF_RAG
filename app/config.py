from pydantic import (
    SecretStr,
)  # Protect sensitive values such as API keys from accidental exposure
from pydantic_settings import (
    BaseSettings,  # provides environment variable management through Pydantic
    SettingsConfigDict,  # Defines configuration options for our settings
)


class Settings(BaseSettings):  # creates our application settings class
    anthropic_api_key: SecretStr  # reads and securely stores our atnropic api key

    model_config = SettingsConfigDict(
        env_file=".env",  # Tells Pydantic to readd variables from .env
        env_file_encoding="utf-8",  # Specifies the file encoding
        extra="ignore",  # Ignorees additional environment variables that aren't defined in the class
    )


settings = Settings()  # Creates the settings object that other modules can import

settings.anthropic_api_key.get_secret_value()
