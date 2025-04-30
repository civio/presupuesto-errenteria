# Adapted from https://djangosnippets.org/snippets/1467/
from django.urls import reverse as django_reverse
from django.conf import settings

import django.urls

def reverse_decorator(func):
    def inner(*args, **kwargs):
        abs_path = func(*args, **kwargs)

        # In production, rewrite URLs to use the prefixes provided by the client
        if hasattr(settings, "USE_PRODUCTION_URLS") and settings.USE_PRODUCTION_URLS is True:
            if abs_path.startswith("/eu/"):
                abs_path = "/aurrekontuadenontzat/eu" + abs_path[3:]
            elif abs_path.startswith("/es/"):
                abs_path = "/presupuestofacil/es" + abs_path[3:]

        return abs_path

    return inner


django.urls.reverse = reverse_decorator(django_reverse)
