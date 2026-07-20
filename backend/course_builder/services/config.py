"""
External AI Services Configuration.

Centralizes the configuration of all external
providers used by the application.
"""

from django.conf import settings


class AISettings:
    """
    AI providers configuration.
    """

    HUGGINGFACE_API_KEY = settings.HUGGINGFACE_API_KEY

    ELEVENLABS_API_KEY = settings.ELEVENLABS_API_KEY

    POLLINATIONS_URL = (
        "https://image.pollinations.ai/prompt"
    )