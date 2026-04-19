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


def test_version_bumped():
    """Version should be 0.2.0+ (negative markup + custom_pricing support)."""
    parts = vmco.__version__.split(".")
    major, minor = int(parts[0]), int(parts[1])
    assert (major, minor) >= (0, 2), f"Expected >= 0.2.0, got {vmco.__version__}"


def test_add_key_signature():
    """add_key accepts custom_pricing kwarg (SDK 0.2.0+)."""
    import inspect
    sig = inspect.signature(VMCO.add_key)
    params = sig.parameters
    assert "custom_pricing" in params
    assert params["custom_pricing"].default is None


def test_register_signature():
    """register accepts promo_code kwarg (SDK 0.2.0+)."""
    import inspect
    sig = inspect.signature(VMCO.register)
    params = sig.parameters
    assert "promo_code" in params
