import os

APP_ENV = os.getenv("APP_ENV")
if APP_ENV not in ("uat", "prod"):
    raise RuntimeError("APP_ENV must be set to 'uat' or 'prod'")  # fail loudly, never guess

_SETTINGS = {
    "uat": {
        "rabbit_vhost": "uat",
        "queue": "uat_blinkit_ads",
        "table": "uat_blinkit_ad_reports",
        "email_to": ["you@yourcompany.com"],
    },
    "prod": {
        "rabbit_vhost": "prod",
        "queue": "blinkit_ads",
        "table": "blinkit_ad_reports",
        "email_to": ["real-team@yourcompany.com"],
    },
}

cfg = _SETTINGS[APP_ENV]
RABBIT_HOST = os.getenv("RABBIT_HOST", "localhost")
RABBIT_USER = os.getenv("RABBIT_USER", "demo")
RABBIT_PASS = os.getenv("RABBIT_PASS", "demo")