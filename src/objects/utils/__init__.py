from django.conf import settings


def get_domain() -> str:
    """
    Obtain the domain/netloc according to settings or configuration.
    """
    return settings.SITE_DOMAIN
