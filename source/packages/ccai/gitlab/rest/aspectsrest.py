"""
    .. module:: aspectsrest
    :platform: Darwin, Linux, Unix, Windows
    :synopsis: Compatibility re-export of :mod:`ccai.restclient.base.aspectsrest`.

    .. moduleauthor:: Myron Walker <myron.walker@gmail.com>

    .. deprecated:: 1.3.0
        The GitLab client no longer carries its own copy of the REST aspects; it uses the shared
        ``codecraftai-restclient-base`` package.  Import from :mod:`ccai.restclient.base.aspectsrest`
        instead.  This module only re-exports the shared names and will be removed in a later major
        release.
"""


__author__ = "Myron Walker"
__copyright__ = "Copyright 2025, Code Craft AI LLC"
__credits__ = []


from ccai.restclient.base.aspectsrest import (
    ActionPattern,
    AspectsRest,
    LoggingPattern,
    DEFAULT_ALLOWED_CONNECTION_EXCEPTIONS,
    DEFAULT_ALLOWED_ERROR_CODES,
    DEFAULT_COMPLETION_INTERVAL,
    DEFAULT_COMPLETION_TIMEOUT,
    DEFAULT_CONNECTION_INTERVAL,
    DEFAULT_CONNECTION_TIMEOUT,
    DEFAULT_INACTIVITY_INTERVAL,
    DEFAULT_INACTIVITY_TIMEOUT,
    DEFAULT_LOGGING_PATTERN,
    DEFAULT_MONITOR_DELAY,
    DEFAULT_MUST_CONNECT,
    DEFAULT_REST_ASPECTS,
    DEFAULT_RETRY_LOGGING_INTERVAL,
)

__all__ = [
    "ActionPattern",
    "AspectsRest",
    "LoggingPattern",
    "DEFAULT_ALLOWED_CONNECTION_EXCEPTIONS",
    "DEFAULT_ALLOWED_ERROR_CODES",
    "DEFAULT_COMPLETION_INTERVAL",
    "DEFAULT_COMPLETION_TIMEOUT",
    "DEFAULT_CONNECTION_INTERVAL",
    "DEFAULT_CONNECTION_TIMEOUT",
    "DEFAULT_INACTIVITY_INTERVAL",
    "DEFAULT_INACTIVITY_TIMEOUT",
    "DEFAULT_LOGGING_PATTERN",
    "DEFAULT_MONITOR_DELAY",
    "DEFAULT_MUST_CONNECT",
    "DEFAULT_REST_ASPECTS",
    "DEFAULT_RETRY_LOGGING_INTERVAL",
]
