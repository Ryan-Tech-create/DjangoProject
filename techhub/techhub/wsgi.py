"""
WSGI config for techhub project.
"""

import os

from django.core.wsgi import get_wsgi_application


os.environ.setdefault("DJANGO_SETTINGS_MODULE", "techhub.settings")

application = get_wsgi_application()
