"""Singer tap for Salesforce Commerce Cloud (SCAPI)."""

from __future__ import annotations

from hotglue_singer_sdk import Stream, Tap
from hotglue_singer_sdk import typing as th
from typing_extensions import override

from tap_salesforce_commerce_scapi import streams

STREAM_TYPES = [
    streams.SitesStream,
    streams.CatalogsStream,
    streams.CatalogsByIdStream,
    streams.CategoriesStream,
    streams.ProductSearchStream,
    streams.ProductsStream,
    streams.ProductVariationsStream,
    streams.PriceBooksStream,
    streams.PriceBookEntriesStream,
    streams.InventoryListsStream,
    streams.ProductInventoryRecordsStream,
    streams.OrdersStream,
    streams.CustomerGroupsStream,
    streams.CustomersStream,
]


# A list of ids given either as a JSON array or as a comma-separated string.
ID_LIST = th.CustomType(
    {
        "anyOf": [
            {"type": "string"},
            {"type": "array", "items": {"type": "string"}},
            {"type": "null"},
        ]
    }
)


class TapSalesforceCommerceSCAPI(Tap):
    """Singer tap for the Salesforce Commerce API (SCAPI)."""

    name = "tap-salesforce-commerce-scapi"

    config_jsonschema = th.PropertiesList(
        th.Property(
            "client_id",
            th.StringType,
            required=True,
            description="Account Manager API client ID",
        ),
        th.Property(
            "client_secret",
            th.StringType,
            required=True,
            description="Account Manager API client secret",
        ),
        th.Property(
            "short_code",
            th.StringType,
            required=True,
            description="SCAPI short code, the first label of https://<short_code>.api.commercecloud.salesforce.com",
        ),
        th.Property(
            "instance_id",
            th.StringType,
            required=True,
            description="Realm and instance, e.g. zyjq_001 (the organization ID is f_ecom_<instance_id>)",
        ),
        th.Property(
            "site_ids",
            ID_LIST,
            description="Sites to sync, as a list or comma-separated string. Defaults to all sites",
        ),
        th.Property(
            "inventory_list_ids",
            ID_LIST,
            description="Inventory lists to sync, as a list or comma-separated string. "
            "Inventory streams are skipped when empty",
        ),
        th.Property(
            "start_date",
            th.DateTimeType,
            description="Earliest modification date to sync for incremental streams",
        ),
        th.Property(
            "page_size",
            th.IntegerType,
            default=200,
            description="Records per request (capped at each endpoint's maximum)",
        ),
    ).to_dict()

    @override
    def discover_streams(self) -> list[Stream]:
        return [stream_class(tap=self) for stream_class in STREAM_TYPES]


if __name__ == "__main__":
    TapSalesforceCommerceSCAPI.cli()
