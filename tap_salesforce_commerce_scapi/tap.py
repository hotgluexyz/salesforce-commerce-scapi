"""SalesforceCommerceSCAPI tap class."""

from __future__ import annotations

from hotglue_singer_sdk import Stream, Tap
from hotglue_singer_sdk import typing as th  # JSON schema typing helpers
from typing_extensions import override

from tap_salesforce_commerce_scapi.streams import (
    CatalogsByIdStream,
    CatalogsStream,
    CategoriesStream,
    InventoryListsStream,
    OrdersStream,
    PriceBookEntriesStream,
    PriceBooksStream,
    ProductInventoryRecordsStream,
    ProductSearchStream,
    ProductsStream,
    ProductVariationsStream,
    SitesStream,
)

STREAM_TYPES = [
    CatalogsByIdStream,
    CatalogsStream,
    CategoriesStream,
    InventoryListsStream,
    OrdersStream,
    PriceBookEntriesStream,
    PriceBooksStream,
    ProductInventoryRecordsStream,
    ProductSearchStream,
    ProductsStream,
    ProductVariationsStream,
    SitesStream,
]


class TapSalesforceCommerceSCAPI(Tap):
    """Singer tap for SalesforceCommerceSCAPI."""

    name = "tap-salesforce-commerce-scapi"

    # TODO: Update this section with the actual config values you expect:
    config_jsonschema = th.PropertiesList(
        th.Property(
            "start_date",
            th.DateTimeType,
            description="The earliest record date to sync",
            default="2000-01-01T00:00:00Z",
        ),
        th.Property(
            "api_url",
            th.StringType,
            description="Base URL for the SalesforceCommerceSCAPI API",
            default="https://api.mysample.com",
        ),
        th.Property(
            "username",
            th.StringType,
            required=True,
            description="The SalesforceCommerceSCAPI username",
        ),
        th.Property(
            "password",
            th.StringType,
            required=True,
            description="The SalesforceCommerceSCAPI password",
        ),
    ).to_dict()

    @override
    def discover_streams(self) -> list[Stream]:
        """Return a list of discovered streams."""
        return [stream_class(tap=self) for stream_class in STREAM_TYPES]


if __name__ == "__main__":
    TapSalesforceCommerceSCAPI.cli()
