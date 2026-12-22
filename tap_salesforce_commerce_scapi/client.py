"""Base stream shared by every SCAPI stream: URL building, auth, paging, errors."""

from __future__ import annotations

from collections.abc import Iterable, Mapping
from datetime import datetime, timezone
from typing import Any

import requests
from hotglue_singer_sdk.exceptions import RetriableAPIError
from hotglue_singer_sdk.streams import RESTStream
from typing_extensions import override

from tap_salesforce_commerce_scapi.auth import SCAPIAuthenticator


def config_list(config: Mapping[str, Any], key: str) -> list[str]:
    """Read a list setting that may be a JSON array or a comma-separated string.
       Currently used for inventory lists and site_ids.
    """
    value = config.get(key) or []
    if isinstance(value, str):
        value = value.split(",")
    return [item.strip() for item in value if item and item.strip()]


def parse_timestamp(value: str | None) -> datetime | None:
    """Parse an ISO-8601 timestamp (Z suffix allowed) into an aware datetime."""
    if not value:
        return None
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    return parsed if parsed.tzinfo else parsed.replace(tzinfo=timezone.utc)


class SCAPIStream(RESTStream):
    """Base class for SCAPI streams.

    Subclasses set api ("<family>/<api>", e.g. "product/catalogs") and
    path (relative to the organization), plus the usual stream attributes.
    """

    api: str
    records_jsonpath = "$.data[*]"
    # List endpoints page with limit/offset; single-object endpoints do not.
    paginated = True
    # Largest limit the endpoint accepts.
    max_page_size = 200
    # Requests carry the parent site as siteId.
    site_scoped = False
    # Per-product lookups answer 404 when the product has no such record.
    skip_not_found = False
    # Custom attributes (c_*) are instance specific: they are collected into
    # one customAttributes object instead of becoming top-level columns.
    custom_attribute_prefix = "c_"

    @override
    @property
    def url_base(self) -> str:
        host = f"https://{self.config['short_code']}.api.commercecloud.salesforce.com"
        return f"{host}/{self.api}/v1/organizations/f_ecom_{self.config['instance_id']}"

    @override
    @property
    def authenticator(self) -> SCAPIAuthenticator:
        return SCAPIAuthenticator.create_for_stream(self)

    @property
    def page_size(self) -> int:
        """Records requested per page."""
        return min(int(self.config.get("page_size") or 200), self.max_page_size)

    def first_visit(self, key: str) -> bool:
        """True the first time key is seen in this run (de-duplicates shared parents)."""
        seen = self.__dict__.setdefault("_seen", set())
        if key in seen:
            return False
        seen.add(key)
        return True

    # ---- pagination -------------------------------------------------------

    @override
    def get_next_page_token(
        self, response: requests.Response, previous_token: Any | None
    ) -> Any | None:
        if not self.paginated or not response.content:
            return None
        body = response.json()
        # SCAPI uses offset based pagination.
        offset = body.get("offset") or previous_token or 0
        limit, total = body.get("limit"), body.get("total")
        if total is None:
            return None
        return offset + limit if limit and offset + limit < total else None

    @override
    def get_url_params(self, context: dict | None, next_page_token: Any | None) -> dict[str, Any]:
        params: dict[str, Any] = {}
        if self.site_scoped:
            params["siteId"] = (context or {})["site_id"]
        if self.paginated and self.rest_method == "GET":
            params.update(limit=self.page_size, offset=next_page_token or 0)
        return {**params, **self.extra_params(context)}

    def extra_params(self, context: dict | None) -> dict[str, Any]:
        """Additional query-string parameters for this stream."""
        return {}

    @override
    def prepare_request_payload(
        self, context: dict | None, next_page_token: Any | None
    ) -> dict | None:
        if self.rest_method != "POST":
            return None
        return {
            **self.search_query(context),
            "limit": self.page_size,
            "offset": next_page_token or 0,
        }

    def search_query(self, context: dict | None) -> dict:
        """Body of a search request (POST streams only)."""
        return {"query": {"matchAllQuery": {}}}

    # ---- responses --------------------------------------------------------

    @override
    def validate_response(self, response: requests.Response) -> None:
        if response.status_code == 404 and self.skip_not_found:
            return
        if response.status_code == 401:
            # Token revoked or expired early: force a fresh one on the retry.
            self.authenticator.last_refreshed = None
            raise RetriableAPIError(self.response_error_message(response), response)
        super().validate_response(response)

    @override
    def _request(
        self, prepared_request: requests.PreparedRequest, context: dict | None
    ) -> requests.Response:
        prepared_request.headers.update(self.authenticator.auth_headers)
        return super()._request(prepared_request, context)

    @override
    def parse_response(self, response: requests.Response) -> Iterable[dict]:
        if response.status_code == 404 or not response.content:
            self.logger.debug("No data for %s", response.url)
            return
        yield from super().parse_response(response)

    @override
    def post_process(self, row: dict, context: dict | None = None) -> dict | None:
        if self.is_older_than_bookmark(row, context):
            return None
        return self.collect_custom_attributes(row)

    def is_older_than_bookmark(self, row: dict, context: dict | None) -> bool:
        """Some SCAPI endpoints cannot filter by modification date, so incremental 
           sync filters here.
        """
        if not self.replication_key:
            return False
        start = self.get_starting_timestamp(context)
        modified = parse_timestamp(row.get(self.replication_key))
        return bool(start and modified and modified < start)

    def collect_custom_attributes(self, row: dict) -> dict:
        """Collect all custom attributes into one object."""
        prefix = self.custom_attribute_prefix
        custom = {k: v for k, v in row.items() if k.startswith(prefix)}
        if not custom:
            return row
        row = {k: v for k, v in row.items() if k not in custom}
        row["customAttributes"] = custom
        return row

    def fetch_json(self, path: str, context: dict | None = None, **params: Any) -> dict:
        """GET one extra resource through the stream's auth and retry handling."""
        url = self.url_base + path
        prepared = self.build_prepared_request(
            method="GET", url=url, params=params, headers=self.http_headers
        )
        response = self.request_decorator(self._request)(prepared, context)
        return response.json() if response.content else {}
