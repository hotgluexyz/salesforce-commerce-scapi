"""SDK standard tests plus the connector definition contract."""

import json
import pathlib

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


def test_connect_ui_params_are_tap_settings():
    """Every field the connect UI collects must be a setting the tap understands."""
    entity = json.loads(pathlib.Path("connector/available_entity.json").read_text())
    settings = TapSalesforceCommerceSCAPI.config_jsonschema["properties"]
    required = set(TapSalesforceCommerceSCAPI.config_jsonschema["required"])
    ui_params = entity["connect_ui_params"]

    assert set(ui_params) <= set(settings)
    # Required settings must all be collected, and optional ones marked as such.
    assert required <= set(ui_params)
    for name, param in ui_params.items():
        assert param.get("required", True) is (name in required)
