"""
config/settings.py

DataSentinel AI

Loads settings.yaml and provides
application-wide configuration access.
"""

from __future__ import annotations

import yaml
from pathlib import Path


CONFIG_DIR = Path(__file__).parent

SETTINGS_FILE = (
    CONFIG_DIR / "settings.yaml"
)


class Settings:

    _settings = None

    @classmethod
    def load(cls):

        if cls._settings is None:

            if not SETTINGS_FILE.exists():

                raise FileNotFoundError(
                    f"Missing configuration file: "
                    f"{SETTINGS_FILE}"
                )

            with open(
                SETTINGS_FILE,
                "r",
                encoding="utf-8"
            ) as file:

                cls._settings = yaml.safe_load(
                    file
                )

        return cls._settings

    @classmethod
    def get(
        cls,
        key: str,
        default=None
    ):

        settings = cls.load()

        return settings.get(
            key,
            default
        )

    @classmethod
    def reload(cls):

        cls._settings = None

        return cls.load()


# =====================================================
# CONVENIENCE ACCESSORS
# =====================================================

def get_app_name():

    return Settings.get(
        "app_name",
        "DataSentinel AI"
    )


def get_max_upload_size():

    return Settings.get(
        "max_upload_size_mb",
        200
    )


def get_supported_formats():

    return Settings.get(
        "supported_formats",
        ["csv"]
    )


def get_openai_model():

    return Settings.get(
        "openai_model",
        "gpt-5.5"
    )


def get_risk_threshold():

    return Settings.get(
        "risk_threshold",
        0.75
    )


# =====================================================
# TEST
# =====================================================

if __name__ == "__main__":

    print(
        Settings.load()
    )

    print(
        get_app_name()
    )

    print(
        get_max_upload_size()
    )