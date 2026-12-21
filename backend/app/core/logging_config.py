"""Logging of the application: one handler for the "cim" loggers. F11 switches to JSON logs.

Uvicorn configures only its own loggers; without this, the app's INFO lines would be lost.
Every module logs under "cim.<area>" (cim.request, cim.errors), so this is the only setup.
"""

import logging

APP_LOGGER = "cim"
_FORMAT = "%(asctime)s %(levelname)-7s %(name)s · %(message)s"


def configure_logging(level: str = "INFO") -> None:
    logger = logging.getLogger(APP_LOGGER)
    logger.setLevel(level)
    if not logger.handlers:  # importing main twice (reload, tests) must not duplicate lines
        handler = logging.StreamHandler()
        handler.setFormatter(logging.Formatter(_FORMAT))
        logger.addHandler(handler)
    logger.propagate = False
