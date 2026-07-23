from pathlib import Path

import django.contrib.admin
import grappelli

from .settings import *  # noqa: F403
from .settings import TEMPLATES as BASE_TEMPLATES

ROOT_URLCONF = "example.urls_comparison"

UNFOLD = {
    "SITE_VIEWS": [],
    "TABS": None,
}

INSTALLED_APPS = [  # noqa: F405
    *INSTALLED_APPS[: INSTALLED_APPS.index("django.contrib.admin")],  # noqa: F405
    "grappelli",
    *INSTALLED_APPS[INSTALLED_APPS.index("django.contrib.admin") :],  # noqa: F405
]

CONTEXT_PROCESSORS = BASE_TEMPLATES[0]["OPTIONS"]["context_processors"]
UNFOLD_TEMPLATES = {
    **BASE_TEMPLATES[0],
    "NAME": "unfold",
}

DJANGO_ADMIN_TEMPLATE_DIR = (
    Path(django.contrib.admin.__file__).resolve().parent / "templates"
)
GRAPPELLI_TEMPLATE_DIR = Path(grappelli.__file__).resolve().parent / "templates"

TEMPLATES = [
    UNFOLD_TEMPLATES,
    {
        "NAME": "django_admin",
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [DJANGO_ADMIN_TEMPLATE_DIR],
        "APP_DIRS": False,
        "OPTIONS": {
            "context_processors": CONTEXT_PROCESSORS,
            "loaders": ["django.template.loaders.filesystem.Loader"],
        },
    },
    {
        "NAME": "grappelli_admin",
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [GRAPPELLI_TEMPLATE_DIR, DJANGO_ADMIN_TEMPLATE_DIR],
        "APP_DIRS": False,
        "OPTIONS": {
            "context_processors": CONTEXT_PROCESSORS,
            "loaders": ["django.template.loaders.filesystem.Loader"],
        },
    },
]
