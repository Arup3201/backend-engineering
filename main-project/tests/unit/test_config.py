from app.config import Settings
from app.errors import ConfigurationError
from dataclasses import FrozenInstanceError
import pytest


def test_from_env():
    settings = Settings.from_env({
        "APP_ENV": "test",
        "LOG_LEVEL": "INFO"
    })

    assert isinstance(settings, Settings)
    assert settings.app_env == "test"
    assert settings.log_level == "INFO"
    assert settings.database_url == None

def test_from_env_all_env_levels():
    env_levels = ["local", "test", "cloud"]
    for env_level in env_levels:
        settings = Settings.from_env({
            "APP_ENV": "test",
            "LOG_LEVEL": "INFO"
        })        
        assert settings.app_env == env_level

def test_from_env_ConfigurationError(subtests):
    invalid_values = [
        {"APP_ENV": ""}, 
        {"APP_ENV": "  "}, 
        {"APP_ENV": "  cloud  "}, 
        {"APP_ENV": None}, 
        {"APP_ENV": "production"},
        {"LOG_LEVEL": "INFO"},
        {"APP_ENV": "local", "LOG_LEVEL": "VERBOSE"}, 
        {"APP_ENV": "local", "LOG_LEVEL": None}, 
        {"APP_ENV": "local", "LOG_LEVEL": ""}, 
        {"APP_ENV": "local", "LOG_LEVEL": "  "}, 
        {"APP_ENV": "local", "LOG_LEVEL": 0}, 
        {"APP_ENV": "local", "DATABASE_URL": False}, 
        {"APP_ENV": "local", "DATABASE_URL": None}, 
        {"APP_ENV": "local", "DATABASE_URL": 123}, 
        {"APP_ENV": "local", "DATABASE_URL": ""}, 
        {"APP_ENV": "local", "DATABASE_URL": "    "}, 
        {}
    ]

    for invalid_value in invalid_values:
        with subtests.test():
            with pytest.raises(ConfigurationError):
                Settings.from_env(invalid_value)

def test_from_env_default_log_level():
    settings = Settings.from_env({
        "APP_ENV": "cloud"
    })

    assert settings.log_level == "INFO"

def test_from_env_log_level_warning():
    settings = Settings.from_env({
        "APP_ENV": "test", 
        "LOG_LEVEL": "WARNING"
    })

    assert settings.log_level == "WARNING"

def test_from_env_log_level_whitespace():
    settings = Settings.from_env({
        "APP_ENV": "cloud", 
        "LOG_LEVEL": "  debug  "
    })

    assert settings.log_level == "DEBUG"

def test_from_env_missing_database_url():
    settings = Settings.from_env({
        "APP_ENV": "cloud", 
    })

    assert settings.database_url is None


def test_from_env_database_url_whitespace():
    settings = Settings.from_env({
        "APP_ENV": "cloud", 
        "DATABASE_URL": "  sqlite://db.sql  "
    })

    assert settings.database_url == "sqlite://db.sql"

def test_settings_is_immutable():
    settings = Settings.from_env({
        "APP_ENV": "test",
        "LOG_LEVEL": "INFO"
    })

    with pytest.raises(FrozenInstanceError):
        settings.app_env = "production"

class TestSettings(Settings):
    pass

def test_from_env_returns_corresponding_cls():
    test_settings = TestSettings.from_env({
        "APP_ENV": "test",
        "LOG_LEVEL": "INFO"
    })

    assert isinstance(test_settings, TestSettings)
