"""SDK standard tests."""

import pytest
from hotglue_singer_sdk.testing import get_standard_tap_tests

from tap_salesforce_commerce_scapi.tap import TapSalesforceCommerceSCAPI

SAMPLE_CONFIG = {
    "client_id": "client",
    "client_secret": "secret",
    "short_code": "abc12345",
    "instance_id": "aaaa_001",
}

# _test_stream_connections makes live HTTP calls; run it against a real config manually.
_STANDARD_TESTS = [
    t
    for t in get_standard_tap_tests(TapSalesforceCommerceSCAPI, config=SAMPLE_CONFIG)
    if getattr(t, "__name__", "") != "_test_stream_connections"
]


@pytest.mark.parametrize("test_func", _STANDARD_TESTS)
def test_standard(test_func):
    """Run built-in SDK tap tests (CLI output and catalog discovery)."""
    test_func()
