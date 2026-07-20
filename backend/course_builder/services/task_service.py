"""
Background Task Service.

This service executes long-running tasks in a separate thread,
allowing the API to respond immediately.

Current implementation:
    - Python threading

Future implementation:
    - Celery
    - Redis
"""

import logging
from threading import Thread

logger = logging.getLogger(__name__)


class TaskService:
    """
    Executes background jobs.
    """

    @staticmethod
    def run(target, *args, **kwargs):
        """
        Executes a function in a daemon thread.
        """

        thread = Thread(
            target=target,
            args=args,
            kwargs=kwargs,
            daemon=True,
        )

        thread.start()

        logger.info(
            "Background task started: %s",
            target.__name__,
        )

        return thread