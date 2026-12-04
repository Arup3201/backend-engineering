from dataclasses import dataclass

from app.errors import ConfigurationError

APP_ENVS = ["local", "test", "cloud"]
LOG_LEVELS = ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]

def is_string(value):
    return isinstance(value, str)

def normalize_log_level(log_level):
    return log_level.strip().upper()

def normalize_db_url(db_url):
    return db_url.strip()

@dataclass(frozen=True)
class Settings:
    app_env: str
    log_level: str
    database_url: str | None

    @classmethod
    def from_env(cls, environ):
        if "APP_ENV" not in environ:
            raise ConfigurationError("APP_ENV is missing in the environment variables")
        elif not is_string(environ.get("APP_ENV")):
            raise ConfigurationError("APP_ENV must be a string")
        elif environ["APP_ENV"] not in APP_ENVS:
            raise ConfigurationError(f"Invalid APP_ENV value. Possible values: {APP_ENVS}")
        app_env = environ["APP_ENV"]

        if "LOG_LEVEL" not in environ:
            log_level = "INFO"
        elif not is_string(environ.get("LOG_LEVEL")):
            raise ConfigurationError("LOG_LEVEL must be a string")
        else:
            normalized_log_level = normalize_log_level(environ["LOG_LEVEL"])
            if normalized_log_level not in LOG_LEVELS:
                raise ConfigurationError(f"LOG_LEVEL can be: {LOG_LEVELS}")
            log_level = normalized_log_level

        if "DATABASE_URL" not in environ:
            database_url = None
        elif not is_string(environ.get("DATABASE_URL")):
            raise ConfigurationError("DATABASE_URL must be a string")
        else:
            database_url = normalize_db_url(environ["DATABASE_URL"])
            if not database_url:
                raise ConfigurationError("DATABASE_URL must be not be empty")
        
        return cls(app_env, log_level, database_url)
