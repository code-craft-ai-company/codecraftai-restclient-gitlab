"""
    Wire tests for :class:`ccai.gitlab.rest.clients.groups.bulkimports.BulkImportsApiGroup`
    over a :class:`RecordingSession`.
"""

import inspect
import json

from ccai.errors.exceptions import HttpNotFoundError

from ccai.gitlab.rest.clients.parameters import bulkimports as parameters

from testbase.testshared.clientfactory import make_gitlab_client
from testbase.testshared.fakesession import FakeSession, RecordingSession


def test_myt444_nested_body_is_sent_as_json() -> None:
    """
        MYT-444: a nested ``dict`` body is sent as ``application/json`` with
        every value intact, instead of being form-encoded (which drops the
        nested values).
    """
    body = {
        "configuration": {"url": "https://source.example", "access_token": "glpat-src"},
        "entities": [{"source_type": "group_entity", "source_full_path": "g", "destination_slug": "g2"}],
    }
    session = RecordingSession([(200, {"id": 1})])
    client = make_gitlab_client(None)
    client._session = session

    params = parameters.BulkImportsPostapiv4bulkimportsParams(body=body)
    client.bulk_imports.postapiv4bulkimports(params)

    sent = session.sent[-1]
    assert sent["headers"].get("Content-Type", "").startswith("application/json"), sent["headers"]

    raw = sent["body"]
    if isinstance(raw, bytes):
        raw = raw.decode("utf-8")
    assert json.loads(raw) == body, raw

    return


def test_myt788_all_optional_operation_keeps_the_none_default() -> None:
    """
        MYT-788 guard: an operation whose parameter class has no required field
        keeps ``params=None`` as its default.
    """
    client = make_gitlab_client(FakeSession([]))
    signature = inspect.signature(client.bulk_imports.postapiv4bulkimports)

    assert signature.parameters["params"].default is None, signature

    return


def test_myt775_post_answered_201_where_the_spec_lists_200_succeeds() -> None:
    """
        MYT-775 / D36: the bundled spec lists only 200 for ``POST /bulk_imports``
        while a live GitLab answers a created resource with 201.  A generated
        call accepts every 2xx status, so the 201 is returned as the result
        instead of raising :class:`HttpOtherCodeError`.
    """
    body = {"configuration": {"url": "https://source.example", "access_token": "glpat-src"}, "entities": []}
    session = FakeSession([(201, {"id": 7, "status": "created"}, None)])
    client = make_gitlab_client(session)

    params = parameters.BulkImportsPostapiv4bulkimportsParams(body=body)
    result = client.bulk_imports.postapiv4bulkimports(params)

    assert len(session.calls) == 1
    assert result.status_code == 201
    assert result.ok is True
    assert result.data == {"id": 7, "status": "created"}

    return


def test_myt775_non_2xx_status_still_raises() -> None:
    """
        MYT-775 / D36 guard: accepting every 2xx does not make any other status
        a success; a 404 still raises its typed error.
    """
    session = FakeSession([(404, {"message": "404 Not Found"}, None)])
    client = make_gitlab_client(session)

    params = parameters.BulkImportsPostapiv4bulkimportsParams(body={"entities": []})

    raised = None
    try:
        client.bulk_imports.postapiv4bulkimports(params)
    except HttpNotFoundError as err:
        raised = err

    assert raised is not None

    return
