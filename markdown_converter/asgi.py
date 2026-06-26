"""
ASGI config for markdown_converter project.
"""

import os
from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'markdown_converter.settings')

application = get_asgi_application()
