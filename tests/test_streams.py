"""Offline tests for auth, paging, error handling and child contexts."""

import pytest
import requests_mock
from hotglue_singer_sdk.exceptions import FatalAPIError

from tap_salesforce_commerce_scapi.auth import SCAPIAuthenticator
from tap_salesforce_commerce_scapi.client import config_list
from tap_salesforce_commerce_scapi.tap import TapSalesforceCommerceSCAPI

CONFIG = {
    "client_id": "client",
    "client_secret": "secret",
    "short_code": "abc12345",
    "instance_id": "aaaa_001",
    "page_size": 2,
}
HOST = "https://abc12345.api.commercecloud.salesforce.com"
ORG = f"{HOST}/{{api}}/v1/organizations/f_ecom_aaaa_001"
TOKEN_URL = "https://account.demandware.com/dwsso/oauth2/access_token"


@pytest.fixture(autouse=True)
def mock_http():
    """Every test gets a working token endpoint; a fresh authenticator singleton."""
    SCAPIAuthenticator._SingletonMeta__single_instance = None
    with requests_mock.Mocker() as mocker:
        mocker.post(TOKEN_URL, json={"access_token": "tok", "expires_in": 1800})
        yield mocker


def stream(name, **overrides):
    tap = TapSalesforceCommerceSCAPI(config={**CONFIG, **overrides}, parse_env_config=False)
    return tap.streams[name]


def test_config_list_accepts_array_and_comma_string():
    assert config_list({"ids": "a, b,,c"}, "ids") == ["a", "b", "c"]
    assert config_list({"ids": ["a", "b"]}, "ids") == ["a", "b"]
    assert config_list({}, "ids") == []


def test_token_request_uses_client_credentials_and_scopes(mock_http):
    mock_http.get(ORG.format(api="site/sites") + "/sites", json={"data": []})
    list(stream("sites").request_records(None))

    body = mock_http.request_history[0].text
    assert "grant_type=client_credentials" in body
    assert "SALESFORCE_COMMERCE_API%3Aaaaa_001" in body
    assert "sfcc.orders.rw" in body
    assert mock_http.request_history[1].headers["Authorization"] == "Bearer tok"


def test_offset_pagination_follows_total(mock_http):
    url = ORG.format(api="product/catalogs") + "/catalogs"
    mock_http.get(
        url,
        [
            {"json": {"limit": 2, "offset": 0, "total": 3, "data": [{"id": "a"}, {"id": "b"}]}},
            {"json": {"limit": 1, "offset": 2, "total": 3, "data": [{"id": "c"}]}},
        ],
    )
    records = list(stream("catalogs").request_records(None))

    assert [r["id"] for r in records] == ["a", "b", "c"]
    offsets = [r.qs["offset"] for r in mock_http.request_history if r.url.startswith(url)]
    assert offsets == [["0"], ["2"]]


def test_pagination_without_total_stops_on_short_page(mock_http):
    url = ORG.format(api="checkout/orders") + "/orders"
    mock_http.get(
        url,
        [
            {"json": {"data": [{"orderNo": "1"}, {"orderNo": "2"}]}},
            {"json": {"data": [{"orderNo": "3"}]}},
        ],
    )
    records = list(stream("orders").request_records({"site_id": "S1"}))

    assert len(records) == 3
    assert mock_http.request_history[1].qs["siteid"] == ["s1"]  # requests_mock lower-cases
    assert mock_http.request_history[2].qs["offset"] == ["2"]


def test_empty_object_response_yields_nothing(mock_http):
    mock_http.get(ORG.format(api="checkout/orders") + "/orders", json={})
    assert list(stream("orders").request_records({"site_id": "S1"})) == []


def test_missing_product_record_is_skipped(mock_http):
    url = (
        ORG.format(api="product/inventory-lists")
        + "/inventory-lists/L1/product-inventory-records/P1"
    )
    mock_http.get(url, status_code=404, json={"title": "Not Found"})
    inventory = stream("product_inventory_records", inventory_list_ids="L1")

    context = {"site_id": "S", "product_id": "P1", "is_master": False}
    assert list(inventory.get_records(context)) == []


def test_unknown_inventory_list_is_an_error(mock_http):
    mock_http.get(
        ORG.format(api="product/inventory-lists") + "/inventory-lists/NOPE", status_code=404
    )
    with pytest.raises(FatalAPIError):
        list(stream("inventory_lists").get_records({"inventory_list_id": "NOPE"}))


def test_inventory_lists_come_only_from_config():
    assert stream("inventory_lists").partitions == []
    ids = stream("inventory_lists", inventory_list_ids="a,b").partitions
    assert ids == [{"inventory_list_id": "a"}, {"inventory_list_id": "b"}]


def test_sites_are_filtered_and_detailed(mock_http):
    sites = ORG.format(api="site/sites") + "/sites"
    mock_http.get(
        sites, json={"limit": 3, "offset": 0, "total": 2, "data": [{"id": "A"}, {"id": "B"}]}
    )
    mock_http.get(sites + "/B", json={"id": "B", "customerListLink": {"customerListId": "L"}})
    sites_stream = stream("sites", site_ids="B")

    (record,) = sites_stream.get_records(None)
    assert sites_stream.get_child_context(record, None) == {"site_id": "B", "customer_list_id": "L"}


def test_custom_attributes_are_collected():
    row = stream("products").post_process({"id": "1", "c_color": "red", "c_size": "M"})
    assert row == {"id": "1", "customAttributes": {"c_color": "red", "c_size": "M"}}


def test_shared_products_are_fetched_once(mock_http):
    mock_http.get(ORG.format(api="product/products") + "/products/P1", json={"id": "P1"})
    products = stream("products")
    context = {"site_id": "S1", "product_id": "P1", "is_master": False}

    first = list(products.get_records(context))
    again = list(products.get_records({**context, "site_id": "S2"}))
    assert [len(first), len(again)] == [1, 0]


def test_orders_last_modified_date_from_converts_offset_start_to_utc():
    orders = stream("orders", start_date="2026-01-01T00:00:00-05:00")
    context = {"site_id": "S1"}
    orders._write_starting_replication_value(context)

    assert orders.extra_params(context)["lastModifiedDateFrom"] == "2026-01-01T05:00:00.000Z"


def test_incremental_streams_drop_rows_older_than_bookmark():
    customers = stream("customers", start_date="2026-01-01T00:00:00Z")
    context = {"customer_list_id": "L", "site_id": "S"}
    customers._write_starting_replication_value(context)  # what the SDK does when a sync starts
    old = {"customerNo": "1", "lastModified": "2025-06-01T00:00:00.000Z"}
    new = {"customerNo": "2", "lastModified": "2026-06-01T00:00:00.000Z"}

    assert customers.post_process(old, context) is None
    assert customers.post_process(new, context)["customerListId"] == "L"


def test_expired_token_is_requested_again(mock_http):
    from datetime import timedelta

    from hotglue_singer_sdk.helpers._util import utc_now

    mock_http.get(ORG.format(api="site/sites") + "/sites", json={"data": []})
    sites = stream("sites")
    list(sites.request_records(None))
    list(sites.request_records(None))
    assert sum(r.url == TOKEN_URL for r in mock_http.request_history) == 1  # token is reused

    sites.authenticator.last_refreshed = utc_now() - timedelta(seconds=1790)  # 30 min lifetime
    list(sites.request_records(None))
    assert sum(r.url == TOKEN_URL for r in mock_http.request_history) == 2


def test_rejected_credentials_raise_invalid_credentials(mock_http):
    from hotglue_etl_exceptions import InvalidCredentialsError

    mock_http.post(TOKEN_URL, status_code=401, json={"error": "invalid_client"})
    with pytest.raises(InvalidCredentialsError):
        list(stream("sites").request_records(None))


def _issue_fresh_token_after_401(mock_http):
    """Next token request returns a new access token."""
    tokens = iter(["old", "new"])
    mock_http.post(
        TOKEN_URL,
        json=lambda *_: {"access_token": next(tokens), "expires_in": 1800},
    )


def test_unauthorized_retry_sends_refreshed_token(mock_http):
    _issue_fresh_token_after_401(mock_http)
    url = ORG.format(api="site/sites") + "/sites"
    sent_auth = []

    def unauthorized_then_ok(request, context):
        sent_auth.append(request.headers["Authorization"])
        if len(sent_auth) == 1:
            context.status_code = 401
            return {"title": "Unauthorized"}
        return {"data": []}

    mock_http.get(url, json=unauthorized_then_ok)
    sites = stream("sites")
    sites.backoff_wait_generator = lambda: iter((0, 0, 0, 0))
    list(sites.request_records(None))

    assert sent_auth == ["Bearer old", "Bearer new"]


def test_fetch_json_retry_sends_refreshed_token(mock_http):
    _issue_fresh_token_after_401(mock_http)
    url = ORG.format(api="site/sites") + "/sites/A"
    sent_auth = []

    def unauthorized_then_ok(request, context):
        sent_auth.append(request.headers["Authorization"])
        if len(sent_auth) == 1:
            context.status_code = 401
            return {"title": "Unauthorized"}
        return {"id": "A"}

    mock_http.get(url, json=unauthorized_then_ok)
    sites = stream("sites")
    sites.backoff_wait_generator = lambda: iter((0, 0, 0, 0))
    assert sites.fetch_json("/sites/A") == {"id": "A"}
    assert sent_auth == ["Bearer old", "Bearer new"]
