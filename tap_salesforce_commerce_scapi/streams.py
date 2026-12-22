"""SCAPI streams.

Stream tree (parent -> children):

    sites -> product_search -> products, product_variations, product_inventory_records
          -> orders, customers, customer_groups
    catalogs -> catalogs_by_id, categories
    price_books -> price_book_entries
    inventory_lists            (IDs come from the inventory_list_ids setting)
"""

from __future__ import annotations

from collections.abc import Iterable
from datetime import timezone
from typing import Any, ClassVar

import requests
from hotglue_singer_sdk import typing as th
from typing_extensions import override

from tap_salesforce_commerce_scapi import schemas
from tap_salesforce_commerce_scapi.client import SCAPIStream, config_list


def properties(*props: th.Property) -> dict:
    """Build a JSON schema from property lists and extra properties."""
    return th.PropertiesList(*props).to_dict()


# --------------------------------------------------------------------------- sites


class SitesStream(SCAPIStream):
    """Sites (optionally limited by site_ids); parent of every site-scoped stream."""

    name = "sites"
    api = "site/sites"
    path = "/sites"
    primary_keys: ClassVar[list[str]] = [
        "id",
    ]
    schema = properties(*schemas.SITE_PROPERTIES)

    @override
    def request_records(self, context: dict | None) -> Iterable[dict]:
        wanted = config_list(self.config, "site_ids")
        for site in super().request_records(context):
            if not wanted or site["id"] in wanted:
                # The list only carries ids; the detail has the customer list link.
                yield self.fetch_json(f"/sites/{site['id']}", context)

    @override
    def get_child_context(self, record: dict, context: dict | None) -> dict:
        customer_list = record.get("customerListLink", {}).get("customerListId")
        return {"site_id": record["id"], "customer_list_id": customer_list or record["id"]}


# ----------------------------------------------------------------------- catalogs


class CatalogsStream(SCAPIStream):
    """Product catalogs."""

    name = "catalogs"
    api = "product/catalogs"
    path = "/catalogs"
    primary_keys: ClassVar[list[str]] = [
        "id",
    ]
    schema = properties(*schemas.CATALOG_PROPERTIES)

    @override
    def get_child_context(self, record: dict, context: dict | None) -> dict:
        return {"catalog_id": record["id"]}


class CatalogsByIdStream(SCAPIStream):
    """One catalog, fetched by id."""

    name = "catalogs_by_id"
    api = "product/catalogs"
    path = "/catalogs/{catalog_id}"
    parent_stream_type = CatalogsStream
    records_jsonpath = "$"
    paginated = False
    primary_keys: ClassVar[list[str]] = [
        "id",
    ]
    schema = properties(*schemas.CATALOG_PROPERTIES)


class CategoriesStream(SCAPIStream):
    """Categories of a catalog."""

    name = "categories"
    api = "product/catalogs"
    path = "/catalogs/{catalog_id}/categories"
    parent_stream_type = CatalogsStream
    primary_keys: ClassVar[list[str]] = ["catalogId", "id"]
    schema = properties(*schemas.CATEGORY_PROPERTIES)


# ----------------------------------------------------------------------- products


class ProductSearchStream(SCAPIStream):
    """Products of a site, via product search.

    SCAPI has no "list products" endpoint, so this stream is also where product ids
    come from. It is full-table: ats and price change without touching
    lastModified.
    """

    name = "product_search"
    api = "product/products"
    path = "/product-search"
    rest_method = "POST"
    records_jsonpath = "$.hits[*]"
    parent_stream_type = SitesStream
    site_scoped = True
    primary_keys: ClassVar[list[str]] = ["siteId", "id"]
    schema = properties(*schemas.PRODUCT_PROPERTIES, th.Property("siteId", th.StringType))

    @override
    def post_process(self, row: dict, context: dict | None = None) -> dict | None:
        row = self.collect_custom_attributes(row)
        row["siteId"] = (context or {})["site_id"]
        return row

    @override
    def get_child_context(self, record: dict, context: dict | None) -> dict:
        return {
            "site_id": record["siteId"],
            "product_id": record["id"],
            "is_master": bool(record.get("type", {}).get("master")),
        }


class ProductChildStream(SCAPIStream):
    """Per-product lookups; a product listed by several sites is fetched once."""

    parent_stream_type = ProductSearchStream
    paginated = False

    def should_fetch(self, context: dict) -> bool:
        """Whether this product needs a request."""
        return self.first_visit(context["product_id"])

    def lookups(self, context: dict) -> list[dict]:
        """Contexts to request for one product (one by default)."""
        return [context]

    @override
    def get_records(self, context: dict | None) -> Iterable[dict[str, Any]]:
        if context and self.should_fetch(context):
            for lookup in self.lookups(context):
                yield from super().get_records(lookup)


class ProductsStream(ProductChildStream):
    """Full product detail (global, not site specific)."""

    name = "products"
    api = "product/products"
    path = "/products/{product_id}"
    records_jsonpath = "$"
    skip_not_found = True
    primary_keys: ClassVar[list[str]] = [
        "id",
    ]
    schema = properties(*schemas.PRODUCT_PROPERTIES)


class ProductVariationsStream(ProductChildStream):
    """Variant ids of master products."""

    name = "product_variations"
    api = "product/products"
    path = "/products/{product_id}/variations"
    paginated = True
    primary_keys: ClassVar[list[str]] = ["masterProductId", "productId"]
    schema = properties(
        th.Property("masterProductId", th.StringType),
        th.Property("productId", th.StringType),
    )

    @override
    def should_fetch(self, context: dict) -> bool:
        return context["is_master"] and super().should_fetch(context)

    @override
    def post_process(self, row: dict, context: dict | None = None) -> dict | None:
        row["masterProductId"] = (context or {})["product_id"]
        return row


# --------------------------------------------------------------------- price books


class PriceBooksStream(SCAPIStream):
    """Price books (site_ids, when set, keeps books assigned to those sites)."""

    name = "price_books"
    api = "product/price-books"
    path = "/price-book-search"
    rest_method = "POST"
    records_jsonpath = "$.hits[*]"
    primary_keys: ClassVar[list[str]] = [
        "id",
    ]
    schema = properties(*schemas.PRICE_BOOK_PROPERTIES)

    @override
    def post_process(self, row: dict, context: dict | None = None) -> dict | None:
        wanted = config_list(self.config, "site_ids")
        assigned = {site["id"] for site in row.get("siteAssignments", [])}
        if wanted and not assigned.intersection(wanted):
            return None
        return row

    @override
    def get_child_context(self, record: dict, context: dict | None) -> dict:
        return {"price_book_id": record["id"]}


class PriceBookEntriesStream(SCAPIStream):
    """Prices of every product in a price book."""

    name = "price_book_entries"
    api = "product/price-books"
    path = "/price-books/{price_book_id}/price-book-entries"
    parent_stream_type = PriceBooksStream
    primary_keys: ClassVar[list[str]] = ["priceBookId", "productId"]
    schema = properties(*schemas.PRICE_BOOK_ENTRY_PROPERTIES)

    @override
    def post_process(self, row: dict, context: dict | None = None) -> dict | None:
        row["priceBookId"] = (context or {})["price_book_id"]
        return row


# -------------------------------------------------------------------- inventory


class InventoryListsStream(SCAPIStream):
    """Inventory lists named in the inventory_list_ids setting (no discovery)."""

    name = "inventory_lists"
    api = "product/inventory-lists"
    path = "/inventory-lists/{inventory_list_id}"
    records_jsonpath = "$"
    paginated = False
    primary_keys: ClassVar[list[str]] = [
        "id",
    ]
    schema = properties(*schemas.INVENTORY_LIST_PROPERTIES)

    @override
    @property
    def partitions(self) -> list[dict]:
        return [{"inventory_list_id": i} for i in config_list(self.config, "inventory_list_ids")]

    @override
    def get_records(self, context: dict | None) -> Iterable[dict[str, Any]]:
        if not context:
            self.logger.warning("No inventory_list_ids configured; skipping inventory streams.")
            return
        yield from super().get_records(context)


class ProductInventoryRecordsStream(ProductChildStream):
    """Stock of each product in each configured inventory list."""

    name = "product_inventory_records"
    api = "product/inventory-lists"
    path = "/inventory-lists/{inventory_list_id}/product-inventory-records/{product_id}"
    records_jsonpath = "$"
    skip_not_found = True
    primary_keys: ClassVar[list[str]] = ["inventoryListId", "productId"]
    schema = properties(*schemas.INVENTORY_RECORD_PROPERTIES)

    @override
    def lookups(self, context: dict) -> list[dict]:
        return [
            {**context, "inventory_list_id": list_id}
            for list_id in config_list(self.config, "inventory_list_ids")
        ]


# ----------------------------------------------------------------------- orders


class OrdersStream(SCAPIStream):
    """Orders of a site, oldest change first."""

    name = "orders"
    api = "checkout/orders"
    path = "/orders"
    parent_stream_type = SitesStream
    site_scoped = True
    primary_keys: ClassVar[list[str]] = ["siteId", "orderNo"]
    replication_key = "lastModified"
    schema = properties(*schemas.ORDER_PROPERTIES)

    @override
    def get_next_page_token(
        self, response: requests.Response, previous_token: Any | None
    ) -> Any | None:
        """Page orders by short page. This endpoint omits total from the response."""
        if not response.content:
            return None
        body = response.json()
        count = len(list(self.parse_response(response)))
        offset = body.get("offset") or previous_token or 0
        return offset + count if count >= self.page_size else None

    @override
    def extra_params(self, context: dict | None) -> dict[str, Any]:
        """
        Orders supports filtering by last modified date, but not by creation date.
        """
        params: dict[str, Any] = {"sortBy": "last_modified_date", "sortOrder": "asc"}
        start = self.get_starting_timestamp(context)
        if start:
            params["lastModifiedDateFrom"] = start.astimezone(timezone.utc).strftime(
                "%Y-%m-%dT%H:%M:%S.000Z"
            )
        return params


# -------------------------------------------------------------------- customers


class CustomerGroupsStream(SCAPIStream):
    """Customer groups of a site."""

    name = "customer_groups"
    api = "customer/customers"
    path = "/customer-groups"
    parent_stream_type = SitesStream
    site_scoped = True
    max_page_size = 50
    primary_keys: ClassVar[list[str]] = ["siteId", "id"]
    schema = properties(*schemas.CUSTOMER_GROUP_PROPERTIES, th.Property("siteId", th.StringType))

    @override
    def post_process(self, row: dict, context: dict | None = None) -> dict | None:
        site_id = (context or {})["site_id"]
        # The list only carries ids; the detail has type, rule and member count.
        detail = self.fetch_json(f"/customer-groups/{row['id']}", context, siteId=site_id)
        return {**detail, "siteId": site_id}


class CustomersStream(SCAPIStream):
    """Customers of each customer list (sites may share a list)."""

    name = "customers"
    api = "customer/customers"
    path = "/customer-lists/{customer_list_id}/customer-search"
    rest_method = "POST"
    records_jsonpath = "$.hits[*].data"
    parent_stream_type = SitesStream
    primary_keys: ClassVar[list[str]] = ["customerListId", "customerNo"]
    replication_key = "lastModified"
    schema = properties(*schemas.CUSTOMER_PROPERTIES, th.Property("customerListId", th.StringType))

    @override
    def get_records(self, context: dict | None) -> Iterable[dict[str, Any]]:
        if context and self.first_visit(context["customer_list_id"]):
            yield from super().get_records(context)

    @override
    def post_process(self, row: dict, context: dict | None = None) -> dict | None:
        kept = super().post_process(row, context)
        if kept is not None:
            kept["customerListId"] = (context or {})["customer_list_id"]
        return kept
