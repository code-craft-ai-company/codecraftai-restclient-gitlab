"""
    Tests for :class:`ccai.gitlab.rest.clients.gitlabrestclient.GitLabRestClient`:
    the generated client exposes every endpoint group bound to itself.
"""

import inspect

from ccai.gitlab.rest.restapigroup import RestApiGroup

from ccai.gitlab.rest.clients.gitlabrestclient import GitLabRestClient
from ccai.gitlab.rest.clients.parameters import branches as branch_parameters

from ccai.gitlab.rest.clients.groups.badges import BadgesApiGroup
from ccai.gitlab.rest.clients.groups.branches import BranchesApiGroup
from ccai.gitlab.rest.clients.groups.broadcastmessages import BroadcastMessagesApiGroup
from ccai.gitlab.rest.clients.groups.jobs import JobsApiGroup

from testbase.testshared.clientfactory import make_gitlab_client, make_test_credential, TEST_HOST, TEST_USERNAME
from testbase.testshared.fakesession import FakeSession


EXPECTED_GROUPS = {
    "access_requests", "admin", "alert_management", "application", "applications", "avatar",
    "badges", "batched_background_migrations", "branches", "broadcast_messages", "bulk_imports",
    "clusters", "jobs", "metadata", "migrations", "pipeline_composition", "plan_limits",
}


def test_client_exposes_every_generated_group_as_restapigroup() -> None:
    """
        Every group property on the client returns a :class:`RestApiGroup`.
    """
    client = make_gitlab_client(None)

    missing = [name for name in EXPECTED_GROUPS if not isinstance(getattr(client, name), RestApiGroup)]

    assert missing == []

    return


def test_client_groups_are_bound_to_the_client() -> None:
    """
        Each group's ``client`` back-reference is the client that owns it.
    """
    client = make_gitlab_client(None)

    unbound = [name for name in EXPECTED_GROUPS if getattr(client, name).client is not client]

    assert unbound == []

    return


def test_client_group_properties_return_typed_groups() -> None:
    """
        The group properties exercised by the wire tests return their
        generated types.
    """
    client = make_gitlab_client(None)

    assert isinstance(client.badges, BadgesApiGroup)
    assert isinstance(client.branches, BranchesApiGroup)
    assert isinstance(client.broadcast_messages, BroadcastMessagesApiGroup)
    assert isinstance(client.jobs, JobsApiGroup)

    return


def test_client_exposes_host_and_credential() -> None:
    """
        The host and credential passed at construction are readable back.
    """
    client = make_gitlab_client(None)

    assert client.host == TEST_HOST
    assert client.credential.username == TEST_USERNAME

    return


def test_myt231_default_client_verifies_certificates() -> None:
    """
        MYT-231: a client built without ``verify_certificate`` verifies the
        server certificate on every call.
    """
    session = FakeSession([(200, [], None)])
    client = make_gitlab_client(session)

    params = branch_parameters.BranchesGetapiv4projectsidrepositorybranchesParams(id="42")
    client.branches.getapiv4projectsidrepositorybranches(params)

    assert session.last_call.verify is True, session.last_call.verify

    return


def test_myt231_constructor_offers_verify_certificate_opt_out() -> None:
    """
        MYT-231: ``verify_certificate=False`` is the explicit opt-out for a lab
        instance with a self-signed certificate.
    """
    signature = inspect.signature(GitLabRestClient.__init__)
    assert "verify_certificate" in signature.parameters, list(signature.parameters)

    session = FakeSession([(200, [], None)])
    client = GitLabRestClient(TEST_HOST, make_test_credential(), verify_certificate=False)
    client._session = session

    params = branch_parameters.BranchesGetapiv4projectsidrepositorybranchesParams(id="42")
    client.branches.getapiv4projectsidrepositorybranches(params)

    assert session.last_call.verify is False

    return
