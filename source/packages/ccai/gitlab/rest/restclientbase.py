
"""
    .. module:: restclientbase
    :platform: Darwin, Linux, Unix, Windows
    :synopsis: The GitLab layer over the shared :class:`ccai.restclient.base.restclientbase.RestClientBase`.

    .. moduleauthor:: Myron Walker <myron.walker@gmail.com>

    The GitLab client used to carry a private copy of the REST client base.  It now subclasses the
    shared base from ``codecraftai-restclient-base``, so the call patterns, aspects handling, TLS
    verification, JSON bodies and re-authentication are the shared ones.  This module keeps only what
    is GitLab specific: token authentication, the ``format_path`` helper the generated groups use and
    the original constructor and ``perform_call`` signatures.
"""


__author__ = "Myron Walker"
__copyright__ = "Copyright 2025, Code Craft AI LLC"
__credits__ = []


from typing import Any, Dict, List, Optional, Union

from urllib.parse import quote

from requests import Session, Response

from ccai.credentials.apitokencredential import ApiTokenCredential
from ccai.credentials.basecredential import BaseCredential
from ccai.credentials.personalapitokencredential import PersonalApiTokenCredential

from ccai.restclient.base.aspectsrest import AspectsRest, DEFAULT_REST_ASPECTS
from ccai.restclient.base.restclientbase import RestClientBase as SharedRestClientBase
from ccai.restclient.base.schemaobject import SchemaObject


class RestClientBase(SharedRestClientBase):
    """
        The :class:`RestClientBase` object is the base of the GitLab REST client.  It is the shared
        :class:`ccai.restclient.base.restclientbase.RestClientBase` plus GitLab token authentication.

        Authentication depends on the credential:

        * :class:`ApiTokenCredential` and :class:`PersonalApiTokenCredential`: the token is sent in the
          :data:`TOKEN_HEADER` header (``PRIVATE-TOKEN``, the spec's ``ApiKeyAuth`` scheme) on every
          call.  No login request is made.
        * any other credential (for example :class:`BasicCredential`): the shared base's ``Basic``
          login request is made.
    """

    # The header GitLab reads a personal, project or group access token from.
    TOKEN_HEADER = "PRIVATE-TOKEN"

    TOKEN_CREDENTIAL_TYPES = (ApiTokenCredential, PersonalApiTokenCredential)

    def __init__(self, host: str, credential: BaseCredential, port: Optional[int] = None, scheme: Optional[str] = "https",
                 aspects: AspectsRest = DEFAULT_REST_ASPECTS, *, headers: Optional[Dict[str, str]] = None,
                 verify_certificate: Optional[Union[bool, str]] = None):
        """
            Initialize the GitLab REST client base.  The positional parameters keep the order of the
            original GitLab client.

            :param host: Hostname for the REST service.
            :param credential: Credential used for authentication.
            :param port: Optional port for the service.
            :param scheme: URL scheme, default is ``https``.
            :param aspects: Default REST aspects.
            :param headers: Optional client level default headers.
            :param verify_certificate: TLS certificate verification.  ``None`` (the default) verifies;
                                       ``False`` turns verification off, for example for a lab
                                       instance with a self-signed certificate; a path names a CA
                                       bundle to verify against.

            :returns: None
        """
        super().__init__(host, credential, port, scheme=scheme, headers=headers,
                         verify_certificate=verify_certificate, aspects=aspects)
        return

    def authenticate(self):
        """
            Establishes the session the client's calls are sent on.  A token credential is installed
            on a new session in the :data:`TOKEN_HEADER` header without a login request; any other
            credential uses the shared base's ``Basic`` login.
        """

        credential = self._credential

        if isinstance(credential, self.TOKEN_CREDENTIAL_TYPES):
            session = Session()
            session.verify = self._verify_certificate
            session.headers[self.TOKEN_HEADER] = credential.token

            self._session = session
        else:
            super().authenticate()

        return

    def perform_call(self, *, leaf: str, method: str, params: Union[Dict[str, str], None], body: Union[Dict[str, Any], List[Any], SchemaObject, str, bytes, None],
                     exp_status: Union[int, List[int]], headers: Optional[Dict[str, str]] = None,
                     context_msg: Optional[str] = None, aspects: Union[AspectsRest, None],
                     data: Optional[Any] = None, allow_redirects: bool = True, stream: bool = False) -> Response:
        """
            Perform a REST call using the specified execution aspects (see the shared
            :meth:`ccai.restclient.base.restclientbase.RestClientBase.perform_call`).

            A ``dict``, ``list`` or :class:`SchemaObject` body is sent as JSON.  Any other ``body``
            (``str``, ``bytes``, a file object) is a raw payload and is sent unchanged, as the GitLab
            client always sent it.

            :param leaf: API leaf path.
            :param method: HTTP method name.
            :param params: Optional query parameters.
            :param body: Optional request body.
            :param exp_status: Expected HTTP status codes.
            :param headers: Optional request headers.
            :param context_msg: Optional context message for logging.
            :param aspects: Aspects controlling call behavior.
            :param data: Optional raw request body.  Mutually exclusive with ``body``.
            :param allow_redirects: When ``False`` a redirect response is returned instead of followed.
            :param stream: When ``True`` the response body is not read up front.

            :returns: The :class:`Response` object for the call.
        """

        if body is not None and data is None and not isinstance(body, (dict, list, SchemaObject)):
            data = body
            body = None

        resp = super().perform_call(leaf=leaf, method=method, params=params, body=body, exp_status=exp_status,
                                    headers=headers, context_msg=context_msg, aspects=aspects, data=data,
                                    allow_redirects=allow_redirects, stream=stream)

        return resp

    def format_path(self, leaf: str, path_params: Dict[str, str]) -> str:
        """
            Substitute templated path parameters into an API leaf.

            Each ``{name}`` placeholder in ``leaf`` is replaced with the
            URL-encoded value supplied in ``path_params``.  Values are quoted
            with an empty ``safe`` set so that reserved characters in a value
            (for example a ``/`` in a branch name) cannot escape their path
            segment and alter the request target.

            :param leaf: API path template containing ``{name}`` placeholders.
            :param path_params: Mapping of placeholder name to value.

            :returns: The leaf with all supplied placeholders substituted.
        """

        formatted_leaf = leaf

        for param_name, param_value in path_params.items():
            placeholder = "{" + param_name + "}"
            encoded_value = quote(str(param_value), safe="")
            formatted_leaf = formatted_leaf.replace(placeholder, encoded_value)

        return formatted_leaf
