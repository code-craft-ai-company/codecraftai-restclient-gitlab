"""
    .. module:: itemsresult
    :platform: Darwin, Linux, Unix, Windows
    :synopsis: Compatibility re-export of :mod:`ccai.restclient.base.itemsresult`.

    .. moduleauthor:: Myron Walker <myron.walker@gmail.com>

    .. deprecated:: 1.3.0
        The GitLab client no longer carries its own copy of the paging result types; it uses the
        shared ``codecraftai-restclient-base`` package.  Import from
        :mod:`ccai.restclient.base.itemsresult` instead.  This module only re-exports the shared
        names and will be removed in a later major release.
"""


__author__ = "Myron Walker"
__copyright__ = "Copyright 2025, Code Craft AI LLC"
__credits__ = []


from ccai.restclient.base.itemsresult import CT, ItemsResult, Paging, PreCannedRequest

__all__ = [
    "CT",
    "ItemsResult",
    "Paging",
    "PreCannedRequest",
]
