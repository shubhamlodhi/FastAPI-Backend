# Import BaseSettings to load config from env variables or .env file
from pydantic_settings import BaseSettings

# Define a settings class
class Settings(BaseSettings):
    app_name: str = "FastAPI Backend"  # Default app name
    debug: bool = True                  # Default debug mode (True)
    # database_url: str = "sqlite:///./test.db"  # Placeholder DB connections
    openai_api_key: str
    # Configure Pydantic to load variables from .env file automatically
    class Config:
        env_file = ".env"

# Create a global settings instance (used throughout the app)
settings = Settings()
