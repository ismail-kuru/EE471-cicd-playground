from pathlib import Path

from django.conf import settings


def app_version(request):
    """Give every template the app's version, read from the VERSION file.

    semantic-release writes this file on each release, and the CD workflow restarts the
    server after pulling it, so the page always shows the version that is deployed.
    """
    try:
        version = (Path(settings.BASE_DIR) / "VERSION").read_text().strip()
    except OSError:
        version = "unknown"
    return {"app_version": version}
