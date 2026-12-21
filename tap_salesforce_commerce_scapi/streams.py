"""Stream type classes for tap-salesforce-commerce-scapi."""

from __future__ import annotations

from typing import ClassVar

from hotglue_singer_sdk import typing as th  # JSON Schema typing helpers

from tap_salesforce_commerce_scapi.client import SalesforceCommerceSCAPIStream


class CatalogsStream(SalesforceCommerceSCAPIStream):
    """Stream for ``catalogs``."""

    name = "catalogs"
    path = "/catalogs"
    # TODO: Replace with your actual primary key column name(s).
    primary_keys: ClassVar[list[str]] = ["id"]
    # TODO: Replace with your actual replication key, or set to None if not incremental.
    replication_key = "modified_at"
    # TODO: Replace with your actual schema.
    schema = th.PropertiesList(
        # TODO: Add the rest of the properties / fields from the API response (types, nested objects, etc.).
        th.Property(
            "id",
            th.StringType,
            description="TODO: Replace with your actual primary key field and type.",
        ),
        th.Property(
            "modified_at",
            th.DateTimeType,
            description="TODO: Replace with your actual replication key field and type (or remove if full-table).",
        ),
    ).to_dict()


class CatalogsByIdStream(SalesforceCommerceSCAPIStream):
    """Stream for ``catalogs_by_id``."""

    name = "catalogs_by_id"
    path = "/catalogs_by_id"
    # TODO: Replace with your actual primary key column name(s).
    primary_keys: ClassVar[list[str]] = ["id"]
    # TODO: Replace with your actual replication key, or set to None if not incremental.
    replication_key = "modified_at"
    # TODO: Replace with your actual schema.
    schema = th.PropertiesList(
        # TODO: Add the rest of the properties / fields from the API response (types, nested objects, etc.).
        th.Property(
            "id",
            th.StringType,
            description="TODO: Replace with your actual primary key field and type.",
        ),
        th.Property(
            "modified_at",
            th.DateTimeType,
            description="TODO: Replace with your actual replication key field and type (or remove if full-table).",
        ),
    ).to_dict()


class CategoriesStream(SalesforceCommerceSCAPIStream):
    """Stream for ``categories``."""

    name = "categories"
    path = "/categories"
    # TODO: Replace with your actual primary key column name(s).
    primary_keys: ClassVar[list[str]] = ["id"]
    # TODO: Replace with your actual replication key, or set to None if not incremental.
    replication_key = "modified_at"
    # TODO: Replace with your actual schema.
    schema = th.PropertiesList(
        # TODO: Add the rest of the properties / fields from the API response (types, nested objects, etc.).
        th.Property(
            "id",
            th.StringType,
            description="TODO: Replace with your actual primary key field and type.",
        ),
        th.Property(
            "modified_at",
            th.DateTimeType,
            description="TODO: Replace with your actual replication key field and type (or remove if full-table).",
        ),
    ).to_dict()


class InventoryListsStream(SalesforceCommerceSCAPIStream):
    """Stream for ``inventory_lists``."""

    name = "inventory_lists"
    path = "/inventory_lists"
    # TODO: Replace with your actual primary key column name(s).
    primary_keys: ClassVar[list[str]] = ["id"]
    # TODO: Replace with your actual replication key, or set to None if not incremental.
    replication_key = "modified_at"
    # TODO: Replace with your actual schema.
    schema = th.PropertiesList(
        # TODO: Add the rest of the properties / fields from the API response (types, nested objects, etc.).
        th.Property(
            "id",
            th.StringType,
            description="TODO: Replace with your actual primary key field and type.",
        ),
        th.Property(
            "modified_at",
            th.DateTimeType,
            description="TODO: Replace with your actual replication key field and type (or remove if full-table).",
        ),
    ).to_dict()


class PriceBooksStream(SalesforceCommerceSCAPIStream):
    """Stream for ``price_books``."""

    name = "price_books"
    path = "/price_books"
    # TODO: Replace with your actual primary key column name(s).
    primary_keys: ClassVar[list[str]] = ["id"]
    # TODO: Replace with your actual replication key, or set to None if not incremental.
    replication_key = "modified_at"
    # TODO: Replace with your actual schema.
    schema = th.PropertiesList(
        # TODO: Add the rest of the properties / fields from the API response (types, nested objects, etc.).
        th.Property(
            "id",
            th.StringType,
            description="TODO: Replace with your actual primary key field and type.",
        ),
        th.Property(
            "modified_at",
            th.DateTimeType,
            description="TODO: Replace with your actual replication key field and type (or remove if full-table).",
        ),
    ).to_dict()


class PriceBookEntriesStream(SalesforceCommerceSCAPIStream):
    """Stream for ``price_book_entries``."""

    name = "price_book_entries"
    path = "/price_book_entries"
    # TODO: Replace with your actual primary key column name(s).
    primary_keys: ClassVar[list[str]] = ["id"]
    # TODO: Replace with your actual replication key, or set to None if not incremental.
    replication_key = "modified_at"
    # TODO: Replace with your actual schema.
    schema = th.PropertiesList(
        # TODO: Add the rest of the properties / fields from the API response (types, nested objects, etc.).
        th.Property(
            "id",
            th.StringType,
            description="TODO: Replace with your actual primary key field and type.",
        ),
        th.Property(
            "modified_at",
            th.DateTimeType,
            description="TODO: Replace with your actual replication key field and type (or remove if full-table).",
        ),
    ).to_dict()


class ProductInventoryRecordsStream(SalesforceCommerceSCAPIStream):
    """Stream for ``product_inventory_records``."""

    name = "product_inventory_records"
    path = "/product_inventory_records"
    # TODO: Replace with your actual primary key column name(s).
    primary_keys: ClassVar[list[str]] = ["id"]
    # TODO: Replace with your actual replication key, or set to None if not incremental.
    replication_key = "modified_at"
    # TODO: Replace with your actual schema.
    schema = th.PropertiesList(
        # TODO: Add the rest of the properties / fields from the API response (types, nested objects, etc.).
        th.Property(
            "id",
            th.StringType,
            description="TODO: Replace with your actual primary key field and type.",
        ),
        th.Property(
            "modified_at",
            th.DateTimeType,
            description="TODO: Replace with your actual replication key field and type (or remove if full-table).",
        ),
    ).to_dict()


class ProductVariationsStream(SalesforceCommerceSCAPIStream):
    """Stream for ``product_variations``."""

    name = "product_variations"
    path = "/product_variations"
    # TODO: Replace with your actual primary key column name(s).
    primary_keys: ClassVar[list[str]] = ["id"]
    # TODO: Replace with your actual replication key, or set to None if not incremental.
    replication_key = "modified_at"
    # TODO: Replace with your actual schema.
    schema = th.PropertiesList(
        # TODO: Add the rest of the properties / fields from the API response (types, nested objects, etc.).
        th.Property(
            "id",
            th.StringType,
            description="TODO: Replace with your actual primary key field and type.",
        ),
        th.Property(
            "modified_at",
            th.DateTimeType,
            description="TODO: Replace with your actual replication key field and type (or remove if full-table).",
        ),
    ).to_dict()


class ProductsStream(SalesforceCommerceSCAPIStream):
    """Stream for ``products``."""

    name = "products"
    path = "/products"
    # TODO: Replace with your actual primary key column name(s).
    primary_keys: ClassVar[list[str]] = ["id"]
    # TODO: Replace with your actual replication key, or set to None if not incremental.
    replication_key = "modified_at"
    # TODO: Replace with your actual schema.
    schema = th.PropertiesList(
        # TODO: Add the rest of the properties / fields from the API response (types, nested objects, etc.).
        th.Property(
            "id",
            th.StringType,
            description="TODO: Replace with your actual primary key field and type.",
        ),
        th.Property(
            "modified_at",
            th.DateTimeType,
            description="TODO: Replace with your actual replication key field and type (or remove if full-table).",
        ),
    ).to_dict()


class ProductSearchStream(SalesforceCommerceSCAPIStream):
    """Stream for ``product_search``."""

    name = "product_search"
    path = "/product_search"
    # TODO: Replace with your actual primary key column name(s).
    primary_keys: ClassVar[list[str]] = ["id"]
    # TODO: Replace with your actual replication key, or set to None if not incremental.
    replication_key = "modified_at"
    # TODO: Replace with your actual schema.
    schema = th.PropertiesList(
        # TODO: Add the rest of the properties / fields from the API response (types, nested objects, etc.).
        th.Property(
            "id",
            th.StringType,
            description="TODO: Replace with your actual primary key field and type.",
        ),
        th.Property(
            "modified_at",
            th.DateTimeType,
            description="TODO: Replace with your actual replication key field and type (or remove if full-table).",
        ),
    ).to_dict()


class SitesStream(SalesforceCommerceSCAPIStream):
    """Stream for ``sites``."""

    name = "sites"
    path = "/sites"
    # TODO: Replace with your actual primary key column name(s).
    primary_keys: ClassVar[list[str]] = ["id"]
    # TODO: Replace with your actual replication key, or set to None if not incremental.
    replication_key = "modified_at"
    # TODO: Replace with your actual schema.
    schema = th.PropertiesList(
        # TODO: Add the rest of the properties / fields from the API response (types, nested objects, etc.).
        th.Property(
            "id",
            th.StringType,
            description="TODO: Replace with your actual primary key field and type.",
        ),
        th.Property(
            "modified_at",
            th.DateTimeType,
            description="TODO: Replace with your actual replication key field and type (or remove if full-table).",
        ),
    ).to_dict()


class OrdersStream(SalesforceCommerceSCAPIStream):
    """Stream for ``orders``."""

    name = "orders"
    path = "/orders"
    # TODO: Replace with your actual primary key column name(s).
    primary_keys: ClassVar[list[str]] = ["id"]
    # TODO: Replace with your actual replication key, or set to None if not incremental.
    replication_key = "modified_at"
    # TODO: Replace with your actual schema.
    schema = th.PropertiesList(
        # TODO: Add the rest of the properties / fields from the API response (types, nested objects, etc.).
        th.Property(
            "id",
            th.StringType,
            description="TODO: Replace with your actual primary key field and type.",
        ),
        th.Property(
            "modified_at",
            th.DateTimeType,
            description="TODO: Replace with your actual replication key field and type (or remove if full-table).",
        ),
    ).to_dict()
