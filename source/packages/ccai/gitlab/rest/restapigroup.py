"""
    .. module:: restapigroup
    :platform: Darwin, Linux, Unix, Windows
    :synopsis: The base of the generated GitLab endpoint groups, built on the shared
               :class:`ccai.restclient.base.restapigroup.RestApiGroup`.

    .. moduleauthor:: Myron Walker <myron.walker@gmail.com>
"""


__author__ = "Myron Walker"
__copyright__ = "Copyright 2025, Code Craft AI LLC"
__credits__ = []


from typing import TYPE_CHECKING

from ccai.restclient.base.restapigroup import RestApiGroup as SharedRestApiGroup

if TYPE_CHECKING:
    from ccai.gitlab.rest.restclientbase import RestClientBase


# The statuses a generated GitLab call accepts as success: every 2xx.  The bundled OpenAPI description
# does not reliably name the success status GitLab answers with (it lists 200 for some POSTs that a
# live server answers with 201), so the generated groups do not hold a call to the listed code.
SUCCESS_STATUS_CODES = tuple(range(200, 300))


class RestApiGroup(SharedRestApiGroup):
    """
        Base class of the generated GitLab endpoint groups.  Everything comes from the shared
        :class:`ccai.restclient.base.restapigroup.RestApiGroup`; the only difference is that
        :attr:`client` keeps the GitLab client's original contract and returns ``None`` (instead of
        raising) once the owning client has been garbage collected.
    """

    @property
    def client(self) -> "RestClientBase":
        """
            The owning REST client.  The group holds its client weakly.

            :returns: The owning client, or ``None`` when it has been garbage collected.
        """
        rtnval = self._client_ref()
        return rtnval
