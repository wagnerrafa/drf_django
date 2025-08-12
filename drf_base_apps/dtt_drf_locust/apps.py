"""App configuration for DTT DRF Locust."""

from django.apps import AppConfig


class BaseConfig(AppConfig):
    """Configuration class for the DTT DRF Locust Django app."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "drf_base_apps.dtt_drf_locust"
