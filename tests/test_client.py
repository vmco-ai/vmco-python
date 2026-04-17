"""Basic smoke tests for the VMCO SDK."""

import vmco
from vmco import VMCO


def test_import():
    """Package imports cleanly."""
    assert VMCO is not None
    assert vmco.__version__


def test_client_instantiation():
    """Client can be created with just an API key."""
    client = VMCO(api_key="vmco-test-key")
    assert client.api_key == "vmco-test-key"
    assert client.base_url == "https://api.vmco.ai"
    assert client.mgmt_url == "https://vmco.ai"


def test_client_custom_urls():
    """Client accepts custom base URLs (for self-hosted deployments)."""
    client = VMCO(
        api_key="vmco-test",
        base_url="https://api.example.com",
        mgmt_url="https://example.com",
    )
    assert client.base_url == "https://api.example.com"
    assert client.mgmt_url == "https://example.com"


def test_trailing_slashes_stripped():
    """Trailing slashes in URLs are normalized."""
    client = VMCO(api_key="vmco-test", base_url="https://api.example.com/")
    assert client.base_url == "https://api.example.com"


def test_headers_format():
    """Auth headers use Bearer format."""
    client = VMCO(api_key="vmco-test-key-123")
    h = client._headers()
    assert h["Authorization"] == "Bearer vmco-test-key-123"
    assert h["Content-Type"] == "application/json"
