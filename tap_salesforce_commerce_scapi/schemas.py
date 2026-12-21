"""Property lists for every stream.

Mostly generated from live SCAPI responses (and the Orders OpenAPI spec for
ORDER_PROPERTIES). Instance-specific c_* custom attributes are not
columns; they are collected into one customAttributes object.
"""

from __future__ import annotations

from hotglue_singer_sdk import typing as th

# Maps keyed by locale, e.g. {"default": "T-Shirt", "fr-FR": "T-shirt"}.
LOCALIZED = th.CustomType({"type": "object", "additionalProperties": {"type": ["string", "null"]}})
# Free-form objects (locale-keyed rich text, variation values, custom attributes).
ANY_OBJECT = th.CustomType({"type": "object"})

SITE_PROPERTIES: list[th.Property] = [
    th.Property("cartridges", th.StringType),
    th.Property("creationDate", th.DateTimeType),
    th.Property("customCartridges", th.StringType),
    th.Property(
        "customerListLink",
        th.ObjectType(
            th.Property("customerListId", th.StringType),
        ),
    ),
    th.Property("displayName", LOCALIZED),
    th.Property("id", th.StringType),
    th.Property("inDeletion", th.BooleanType),
    th.Property("lastModified", th.DateTimeType),
    th.Property("siteCatalogId", th.StringType),
    th.Property("storefrontStatus", th.StringType),
]

CATALOG_PROPERTIES: list[th.Property] = [
    th.Property("assignedProductCount", th.IntegerType),
    th.Property(
        "assignedSites",
        th.ArrayType(
            th.ObjectType(
                th.Property("cartridges", th.StringType),
                th.Property("creationDate", th.DateTimeType),
                th.Property(
                    "customerListLink",
                    th.ObjectType(
                        th.Property("customerListId", th.StringType),
                    ),
                ),
                th.Property("displayName", LOCALIZED),
                th.Property("id", th.StringType),
                th.Property("inDeletion", th.BooleanType),
                th.Property("lastModified", th.DateTimeType),
                th.Property("storefrontStatus", th.StringType),
            )
        ),
    ),
    th.Property("categoryCount", th.IntegerType),
    th.Property("creationDate", th.DateTimeType),
    th.Property("description", LOCALIZED),
    th.Property("id", th.StringType),
    th.Property("lastModified", th.DateTimeType),
    th.Property("name", LOCALIZED),
    th.Property("online", th.BooleanType),
    th.Property("ownedProductCount", th.IntegerType),
    th.Property("recommendationCount", th.IntegerType),
    th.Property("rootCategory", th.StringType),
    th.Property("customAttributes", ANY_OBJECT),
]

CATEGORY_PROPERTIES: list[th.Property] = [
    th.Property("catalogId", th.StringType),
    th.Property("creationDate", th.DateTimeType),
    th.Property("description", LOCALIZED),
    th.Property("id", th.StringType),
    th.Property("image", th.StringType),
    th.Property("lastModified", th.DateTimeType),
    th.Property("name", LOCALIZED),
    th.Property("online", th.BooleanType),
    th.Property("pageDescription", LOCALIZED),
    th.Property("pageKeywords", LOCALIZED),
    th.Property("pageTitle", LOCALIZED),
    th.Property("parentCategoryId", th.StringType),
    th.Property(
        "paths",
        th.ArrayType(
            th.ObjectType(
                th.Property("id", th.StringType),
                th.Property("name", LOCALIZED),
            )
        ),
    ),
    th.Property("position", th.NumberType),
    th.Property(
        "sortingRules",
        th.ArrayType(
            th.ObjectType(
                th.Property("creationDate", th.DateTimeType),
                th.Property("description", th.StringType),
                th.Property("id", th.StringType),
                th.Property("lastModified", th.DateTimeType),
                th.Property(
                    "productSortingRuleSteps",
                    th.ArrayType(
                        th.ObjectType(
                            th.Property("attributeId", th.StringType),
                            th.Property("direction", th.StringType),
                            th.Property("isSystem", th.BooleanType),
                            th.Property("position", th.IntegerType),
                            th.Property("textRelevanceIncluded", th.BooleanType),
                            th.Property("typeId", th.StringType),
                        )
                    ),
                ),
                th.Property("ruleContext", th.StringType),
                th.Property("site", th.StringType),
            )
        ),
    ),
    th.Property("customAttributes", ANY_OBJECT),
]

PRODUCT_PROPERTIES: list[th.Property] = [
    th.Property(
        "assignedCategories",
        th.ArrayType(
            th.ObjectType(
                th.Property("catalogId", th.StringType),
                th.Property("categoryId", th.StringType),
            )
        ),
    ),
    th.Property("ats", th.IntegerType),
    th.Property("brand", th.StringType),
    th.Property(
        "bundledProducts",
        th.ArrayType(
            th.ObjectType(
                th.Property(
                    "assignedCategories",
                    th.ArrayType(
                        th.ObjectType(
                            th.Property("catalogId", th.StringType),
                            th.Property("categoryId", th.StringType),
                        )
                    ),
                ),
                th.Property("ats", th.IntegerType),
                th.Property("brand", th.StringType),
                th.Property("c_color", th.StringType),
                th.Property("c_gameGenre", th.ArrayType(th.StringType)),
                th.Property("c_gameRating", th.StringType),
                th.Property("c_gameSystemType", th.StringType),
                th.Property("c_refinementColor", th.StringType),
                th.Property("c_size", th.StringType),
                th.Property(
                    "c_tabDescription",
                    th.ObjectType(
                        th.Property("markup", th.StringType),
                        th.Property("source", th.StringType),
                    ),
                ),
                th.Property("c_width", th.StringType),
                th.Property(
                    "classificationCategory",
                    th.ObjectType(
                        th.Property("catalogId", th.StringType),
                        th.Property("categoryId", th.StringType),
                    ),
                ),
                th.Property("creationDate", th.DateTimeType),
                th.Property("id", th.StringType),
                th.Property(
                    "imageGroups",
                    th.ArrayType(
                        th.ObjectType(
                            th.Property(
                                "images",
                                th.ArrayType(
                                    th.ObjectType(
                                        th.Property("absUrl", th.StringType),
                                        th.Property("alt", LOCALIZED),
                                        th.Property("disBaseUrl", th.StringType),
                                        th.Property("path", th.StringType),
                                        th.Property("title", LOCALIZED),
                                    )
                                ),
                            ),
                            th.Property(
                                "variationAttributes",
                                th.ArrayType(
                                    th.ObjectType(
                                        th.Property("id", th.StringType),
                                        th.Property(
                                            "values",
                                            th.ArrayType(
                                                th.ObjectType(
                                                    th.Property("value", th.StringType),
                                                )
                                            ),
                                        ),
                                    )
                                ),
                            ),
                            th.Property("viewType", th.StringType),
                        )
                    ),
                ),
                th.Property("inStock", th.BooleanType),
                th.Property("lastModified", th.DateTimeType),
                th.Property(
                    "master",
                    th.ObjectType(
                        th.Property("masterId", th.StringType),
                        th.Property("orderable", th.BooleanType),
                    ),
                ),
                th.Property("name", LOCALIZED),
                th.Property("online", th.BooleanType),
                th.Property("onlineFlag", ANY_OBJECT),
                th.Property("owningCatalogId", th.StringType),
                th.Property("owningCatalogName", LOCALIZED),
                th.Property("pageDescription", LOCALIZED),
                th.Property("pageKeywords", LOCALIZED),
                th.Property("pageTitle", LOCALIZED),
                th.Property("price", th.NumberType),
                th.Property("priceCurrency", th.StringType),
                th.Property("pricePerUnit", th.NumberType),
                th.Property(
                    "primaryCategories",
                    th.ArrayType(
                        th.ObjectType(
                            th.Property("catalogId", th.StringType),
                            th.Property("categoryId", th.StringType),
                        )
                    ),
                ),
                th.Property("primaryCategoryId", th.StringType),
                th.Property(
                    "productOptions",
                    th.ArrayType(
                        th.ObjectType(
                            th.Property("customName", LOCALIZED),
                            th.Property("defaultProductOptionValue", th.StringType),
                            th.Property("id", th.StringType),
                            th.Property("name", th.StringType),
                            th.Property("shared", th.BooleanType),
                            th.Property("sortingMode", th.StringType),
                            th.Property(
                                "values",
                                th.ArrayType(
                                    th.ObjectType(
                                        th.Property("defaultProductOptionValue", th.BooleanType),
                                        th.Property("id", th.StringType),
                                        th.Property(
                                            "optionPrices",
                                            th.ArrayType(
                                                th.ObjectType(
                                                    th.Property("currencyMnemonic", th.StringType),
                                                    th.Property("value", th.NumberType),
                                                )
                                            ),
                                        ),
                                        th.Property("value", LOCALIZED),
                                    )
                                ),
                            ),
                        )
                    ),
                ),
                th.Property("searchable", ANY_OBJECT),
                th.Property("taxClassId", th.StringType),
                th.Property(
                    "type",
                    th.ObjectType(
                        th.Property("bundled", th.BooleanType),
                        th.Property("item", th.BooleanType),
                        th.Property("option", th.BooleanType),
                        th.Property("variant", th.BooleanType),
                    ),
                ),
                th.Property("unitQuantity", th.IntegerType),
                th.Property("upc", th.StringType),
                th.Property("validFrom", ANY_OBJECT),
                th.Property("variationValues", ANY_OBJECT),
            )
        ),
    ),
    th.Property(
        "classificationCategory",
        th.ObjectType(
            th.Property("catalogId", th.StringType),
            th.Property("categoryId", th.StringType),
        ),
    ),
    th.Property("creationDate", th.DateTimeType),
    th.Property("id", th.StringType),
    th.Property(
        "image",
        th.ObjectType(
            th.Property("absUrl", th.StringType),
            th.Property("alt", LOCALIZED),
            th.Property("disBaseUrl", th.StringType),
            th.Property("path", th.StringType),
            th.Property("title", LOCALIZED),
        ),
    ),
    th.Property(
        "imageGroups",
        th.ArrayType(
            th.ObjectType(
                th.Property(
                    "images",
                    th.ArrayType(
                        th.ObjectType(
                            th.Property("absUrl", th.StringType),
                            th.Property("alt", LOCALIZED),
                            th.Property("disBaseUrl", th.StringType),
                            th.Property("path", th.StringType),
                            th.Property("title", LOCALIZED),
                        )
                    ),
                ),
                th.Property(
                    "variationAttributes",
                    th.ArrayType(
                        th.ObjectType(
                            th.Property("id", th.StringType),
                            th.Property(
                                "values",
                                th.ArrayType(
                                    th.ObjectType(
                                        th.Property("value", th.StringType),
                                    )
                                ),
                            ),
                        )
                    ),
                ),
                th.Property("viewType", th.StringType),
            )
        ),
    ),
    th.Property("inStock", th.BooleanType),
    th.Property("lastModified", th.DateTimeType),
    th.Property("longDescription", ANY_OBJECT),
    th.Property(
        "master",
        th.ObjectType(
            th.Property("masterId", th.StringType),
            th.Property("orderable", th.BooleanType),
        ),
    ),
    th.Property("name", LOCALIZED),
    th.Property("online", th.BooleanType),
    th.Property("onlineFlag", ANY_OBJECT),
    th.Property("owningCatalogId", th.StringType),
    th.Property("owningCatalogName", LOCALIZED),
    th.Property("pageDescription", LOCALIZED),
    th.Property("pageKeywords", LOCALIZED),
    th.Property("pageTitle", LOCALIZED),
    th.Property("price", th.NumberType),
    th.Property("priceCurrency", th.StringType),
    th.Property("pricePerUnit", th.NumberType),
    th.Property(
        "primaryCategories",
        th.ArrayType(
            th.ObjectType(
                th.Property("catalogId", th.StringType),
                th.Property("categoryId", th.StringType),
            )
        ),
    ),
    th.Property("primaryCategoryId", th.StringType),
    th.Property(
        "productBundles",
        th.ArrayType(
            th.ObjectType(
                th.Property(
                    "assignedCategories",
                    th.ArrayType(
                        th.ObjectType(
                            th.Property("catalogId", th.StringType),
                            th.Property("categoryId", th.StringType),
                        )
                    ),
                ),
                th.Property("ats", th.IntegerType),
                th.Property("brand", th.StringType),
                th.Property("c_isNewtest", th.BooleanType),
                th.Property("c_isSale", th.BooleanType),
                th.Property(
                    "classificationCategory",
                    th.ObjectType(
                        th.Property("catalogId", th.StringType),
                        th.Property("categoryId", th.StringType),
                    ),
                ),
                th.Property("creationDate", th.DateTimeType),
                th.Property("id", th.StringType),
                th.Property(
                    "imageGroups",
                    th.ArrayType(
                        th.ObjectType(
                            th.Property(
                                "images",
                                th.ArrayType(
                                    th.ObjectType(
                                        th.Property("absUrl", th.StringType),
                                        th.Property("alt", LOCALIZED),
                                        th.Property("disBaseUrl", th.StringType),
                                        th.Property("path", th.StringType),
                                        th.Property("title", LOCALIZED),
                                    )
                                ),
                            ),
                            th.Property("viewType", th.StringType),
                        )
                    ),
                ),
                th.Property("inStock", th.BooleanType),
                th.Property("lastModified", th.DateTimeType),
                th.Property("name", LOCALIZED),
                th.Property("online", th.BooleanType),
                th.Property("onlineFlag", ANY_OBJECT),
                th.Property("owningCatalogId", th.StringType),
                th.Property("owningCatalogName", LOCALIZED),
                th.Property("price", th.NumberType),
                th.Property("priceCurrency", th.StringType),
                th.Property("pricePerUnit", th.NumberType),
                th.Property(
                    "primaryCategories",
                    th.ArrayType(
                        th.ObjectType(
                            th.Property("catalogId", th.StringType),
                            th.Property("categoryId", th.StringType),
                        )
                    ),
                ),
                th.Property("primaryCategoryId", th.StringType),
                th.Property(
                    "productOptions",
                    th.ArrayType(
                        th.ObjectType(
                            th.Property("customName", LOCALIZED),
                            th.Property("defaultProductOptionValue", th.StringType),
                            th.Property("id", th.StringType),
                            th.Property("name", th.StringType),
                            th.Property("shared", th.BooleanType),
                            th.Property("sortingMode", th.StringType),
                            th.Property(
                                "values",
                                th.ArrayType(
                                    th.ObjectType(
                                        th.Property("defaultProductOptionValue", th.BooleanType),
                                        th.Property("id", th.StringType),
                                        th.Property(
                                            "optionPrices",
                                            th.ArrayType(
                                                th.ObjectType(
                                                    th.Property("currencyMnemonic", th.StringType),
                                                    th.Property("value", th.NumberType),
                                                )
                                            ),
                                        ),
                                        th.Property("value", LOCALIZED),
                                    )
                                ),
                            ),
                        )
                    ),
                ),
                th.Property("searchable", ANY_OBJECT),
                th.Property("taxClassId", th.StringType),
                th.Property(
                    "type",
                    th.ObjectType(
                        th.Property("bundle", th.BooleanType),
                        th.Property("option", th.BooleanType),
                    ),
                ),
                th.Property("unitQuantity", th.IntegerType),
            )
        ),
    ),
    th.Property(
        "productOptions",
        th.ArrayType(
            th.ObjectType(
                th.Property("customName", LOCALIZED),
                th.Property("defaultProductOptionValue", th.StringType),
                th.Property("id", th.StringType),
                th.Property("name", th.StringType),
                th.Property("shared", th.BooleanType),
                th.Property("sortingMode", th.StringType),
                th.Property(
                    "values",
                    th.ArrayType(
                        th.ObjectType(
                            th.Property("defaultProductOptionValue", th.BooleanType),
                            th.Property("id", th.StringType),
                            th.Property(
                                "optionPrices",
                                th.ArrayType(
                                    th.ObjectType(
                                        th.Property("currencyMnemonic", th.StringType),
                                        th.Property("value", th.NumberType),
                                    )
                                ),
                            ),
                            th.Property("value", LOCALIZED),
                        )
                    ),
                ),
            )
        ),
    ),
    th.Property(
        "productSets",
        th.ArrayType(
            th.ObjectType(
                th.Property(
                    "assignedCategories",
                    th.ArrayType(
                        th.ObjectType(
                            th.Property("catalogId", th.StringType),
                            th.Property("categoryId", th.StringType),
                        )
                    ),
                ),
                th.Property("ats", th.IntegerType),
                th.Property("creationDate", th.DateTimeType),
                th.Property("id", th.StringType),
                th.Property(
                    "imageGroups",
                    th.ArrayType(
                        th.ObjectType(
                            th.Property(
                                "images",
                                th.ArrayType(
                                    th.ObjectType(
                                        th.Property("absUrl", th.StringType),
                                        th.Property("alt", LOCALIZED),
                                        th.Property("disBaseUrl", th.StringType),
                                        th.Property("path", th.StringType),
                                        th.Property("title", LOCALIZED),
                                    )
                                ),
                            ),
                            th.Property("viewType", th.StringType),
                        )
                    ),
                ),
                th.Property("inStock", th.BooleanType),
                th.Property("lastModified", th.DateTimeType),
                th.Property("name", LOCALIZED),
                th.Property("online", th.BooleanType),
                th.Property("onlineFlag", ANY_OBJECT),
                th.Property("owningCatalogId", th.StringType),
                th.Property("owningCatalogName", LOCALIZED),
                th.Property("price", th.NumberType),
                th.Property("priceCurrency", th.StringType),
                th.Property("pricePerUnit", th.NumberType),
                th.Property(
                    "primaryCategories",
                    th.ArrayType(
                        th.ObjectType(
                            th.Property("catalogId", th.StringType),
                            th.Property("categoryId", th.StringType),
                        )
                    ),
                ),
                th.Property("primaryCategoryId", th.StringType),
                th.Property("searchable", ANY_OBJECT),
                th.Property(
                    "type",
                    th.ObjectType(
                        th.Property("set", th.BooleanType),
                    ),
                ),
                th.Property("unitQuantity", th.IntegerType),
            )
        ),
    ),
    th.Property("searchable", ANY_OBJECT),
    th.Property(
        "setProducts",
        th.ArrayType(
            th.ObjectType(
                th.Property(
                    "assignedCategories",
                    th.ArrayType(
                        th.ObjectType(
                            th.Property("catalogId", th.StringType),
                            th.Property("categoryId", th.StringType),
                        )
                    ),
                ),
                th.Property("ats", th.IntegerType),
                th.Property("brand", th.StringType),
                th.Property("c_color", th.StringType),
                th.Property("c_isNewtest", th.BooleanType),
                th.Property("c_isSale", th.BooleanType),
                th.Property("c_refinementColor", th.StringType),
                th.Property("c_size", th.StringType),
                th.Property("c_styleNumber", th.StringType),
                th.Property(
                    "c_tabDescription",
                    th.ObjectType(
                        th.Property("markup", th.StringType),
                        th.Property("source", th.StringType),
                    ),
                ),
                th.Property(
                    "c_tabDetails",
                    th.ObjectType(
                        th.Property("markup", th.StringType),
                        th.Property("source", th.StringType),
                    ),
                ),
                th.Property("c_width", th.StringType),
                th.Property(
                    "classificationCategory",
                    th.ObjectType(
                        th.Property("catalogId", th.StringType),
                        th.Property("categoryId", th.StringType),
                    ),
                ),
                th.Property("creationDate", th.DateTimeType),
                th.Property("id", th.StringType),
                th.Property(
                    "imageGroups",
                    th.ArrayType(
                        th.ObjectType(
                            th.Property(
                                "images",
                                th.ArrayType(
                                    th.ObjectType(
                                        th.Property("absUrl", th.StringType),
                                        th.Property("alt", LOCALIZED),
                                        th.Property("disBaseUrl", th.StringType),
                                        th.Property("path", th.StringType),
                                        th.Property("title", LOCALIZED),
                                    )
                                ),
                            ),
                            th.Property(
                                "variationAttributes",
                                th.ArrayType(
                                    th.ObjectType(
                                        th.Property("id", th.StringType),
                                        th.Property(
                                            "values",
                                            th.ArrayType(
                                                th.ObjectType(
                                                    th.Property("value", th.StringType),
                                                )
                                            ),
                                        ),
                                    )
                                ),
                            ),
                            th.Property("viewType", th.StringType),
                        )
                    ),
                ),
                th.Property("inStock", th.BooleanType),
                th.Property("lastModified", th.DateTimeType),
                th.Property(
                    "master",
                    th.ObjectType(
                        th.Property("masterId", th.StringType),
                        th.Property("orderable", th.BooleanType),
                    ),
                ),
                th.Property("name", LOCALIZED),
                th.Property("online", th.BooleanType),
                th.Property("onlineFlag", ANY_OBJECT),
                th.Property("owningCatalogId", th.StringType),
                th.Property("owningCatalogName", LOCALIZED),
                th.Property("pageDescription", LOCALIZED),
                th.Property("pageKeywords", LOCALIZED),
                th.Property("pageTitle", LOCALIZED),
                th.Property("price", th.NumberType),
                th.Property("priceCurrency", th.StringType),
                th.Property("pricePerUnit", th.NumberType),
                th.Property(
                    "primaryCategories",
                    th.ArrayType(
                        th.ObjectType(
                            th.Property("catalogId", th.StringType),
                            th.Property("categoryId", th.StringType),
                        )
                    ),
                ),
                th.Property("primaryCategoryId", th.StringType),
                th.Property("searchable", ANY_OBJECT),
                th.Property("taxClassId", th.StringType),
                th.Property(
                    "type",
                    th.ObjectType(
                        th.Property("item", th.BooleanType),
                        th.Property("master", th.BooleanType),
                        th.Property("partOfProductSet", th.BooleanType),
                        th.Property("variant", th.BooleanType),
                    ),
                ),
                th.Property("unitQuantity", th.IntegerType),
                th.Property("upc", th.StringType),
                th.Property("validFrom", ANY_OBJECT),
                th.Property(
                    "variants",
                    th.ArrayType(
                        th.ObjectType(
                            th.Property("orderable", th.BooleanType),
                            th.Property("productId", th.StringType),
                            th.Property("variationValues", ANY_OBJECT),
                        )
                    ),
                ),
                th.Property("variationValues", ANY_OBJECT),
            )
        ),
    ),
    th.Property("shortDescription", ANY_OBJECT),
    th.Property("taxClassId", th.StringType),
    th.Property(
        "type",
        th.ObjectType(
            th.Property("bundle", th.BooleanType),
            th.Property("bundled", th.BooleanType),
            th.Property("item", th.BooleanType),
            th.Property("master", th.BooleanType),
            th.Property("option", th.BooleanType),
            th.Property("partOfProductSet", th.BooleanType),
            th.Property("set", th.BooleanType),
            th.Property("variant", th.BooleanType),
        ),
    ),
    th.Property("unitQuantity", th.IntegerType),
    th.Property("upc", th.StringType),
    th.Property("validFrom", ANY_OBJECT),
    th.Property(
        "variants",
        th.ArrayType(
            th.ObjectType(
                th.Property("orderable", th.BooleanType),
                th.Property("productId", th.StringType),
                th.Property("variationValues", ANY_OBJECT),
            )
        ),
    ),
    th.Property(
        "variationAttributes",
        th.ArrayType(
            th.ObjectType(
                th.Property("attributeDefinitionId", th.StringType),
                th.Property("attributeDefinitionName", LOCALIZED),
                th.Property("id", th.StringType),
                th.Property("name", LOCALIZED),
                th.Property("shared", th.BooleanType),
                th.Property("slicing", th.BooleanType),
                th.Property(
                    "values",
                    th.ArrayType(
                        th.ObjectType(
                            th.Property("name", LOCALIZED),
                            th.Property("orderable", th.BooleanType),
                            th.Property("position", th.NumberType),
                            th.Property("value", th.StringType),
                        )
                    ),
                ),
                th.Property("variationAttributeType", th.StringType),
            )
        ),
    ),
    th.Property("variationValues", ANY_OBJECT),
    th.Property("customAttributes", ANY_OBJECT),
]

INVENTORY_LIST_PROPERTIES: list[th.Property] = [
    th.Property("assignedSites", th.ArrayType(th.StringType)),
    th.Property("creationDate", th.DateTimeType),
    th.Property("defaultInStock", th.BooleanType),
    th.Property("description", th.StringType),
    th.Property("id", th.StringType),
    th.Property("lastModified", th.DateTimeType),
    th.Property("onOrderInventoryEnabled", th.BooleanType),
    th.Property("useBundleInventoryOnly", th.BooleanType),
]

INVENTORY_RECORD_PROPERTIES: list[th.Property] = [
    th.Property(
        "allocation",
        th.ObjectType(
            th.Property("amount", th.IntegerType),
            th.Property("resetDate", th.DateTimeType),
        ),
    ),
    th.Property("ats", th.IntegerType),
    th.Property("creationDate", th.DateTimeType),
    th.Property("inventoryListId", th.StringType),
    th.Property("inventoryTurnover", th.IntegerType),
    th.Property("lastModified", th.DateTimeType),
    th.Property("perpetualFlag", th.BooleanType),
    th.Property("preOrderBackOrderHandling", th.StringType),
    th.Property("productId", th.StringType),
    th.Property("quantityOnOrder", th.IntegerType),
    th.Property("stockLevel", th.IntegerType),
    th.Property("customAttributes", ANY_OBJECT),
]

CUSTOMER_PROPERTIES: list[th.Property] = [
    th.Property("birthday", th.StringType),
    th.Property("creationDate", th.DateTimeType),
    th.Property(
        "credentials",
        th.ObjectType(
            th.Property("enabled", th.BooleanType),
            th.Property("locked", th.BooleanType),
            th.Property("login", th.StringType),
        ),
    ),
    th.Property("customerId", th.StringType),
    th.Property("customerNo", th.StringType),
    th.Property("email", th.StringType),
    th.Property("firstName", th.StringType),
    th.Property("gender", th.IntegerType),
    th.Property("lastLoginTime", th.DateTimeType),
    th.Property("lastModified", th.DateTimeType),
    th.Property("lastName", th.StringType),
    th.Property("lastVisitTime", th.DateTimeType),
    th.Property("phoneHome", th.StringType),
    th.Property("preferredLocale", th.StringType),
    th.Property("previousLoginTime", th.DateTimeType),
    th.Property("previousVisitTime", th.DateTimeType),
    th.Property(
        "primaryAddress",
        th.ObjectType(
            th.Property("address1", th.StringType),
            th.Property("addressId", th.StringType),
            th.Property("city", th.StringType),
            th.Property("countryCode", th.StringType),
            th.Property("creationDate", th.DateTimeType),
            th.Property("etag", th.StringType),
            th.Property("firstName", th.StringType),
            th.Property("fullName", th.StringType),
            th.Property("lastModified", th.DateTimeType),
            th.Property("lastName", th.StringType),
            th.Property("phone", th.StringType),
            th.Property("postalCode", th.StringType),
            th.Property("stateCode", th.StringType),
        ),
    ),
    th.Property("customAttributes", ANY_OBJECT),
]

PRICE_BOOK_PROPERTIES: list[th.Property] = [
    th.Property("creationDate", th.DateTimeType),
    th.Property("currencyCode", th.StringType),
    th.Property("displayName", LOCALIZED),
    th.Property("id", th.StringType),
    th.Property("lastModified", th.DateTimeType),
    th.Property("online", th.BooleanType),
    th.Property("parent", th.StringType),
    th.Property(
        "siteAssignments",
        th.ArrayType(
            th.ObjectType(
                th.Property("cartridges", th.StringType),
                th.Property("creationDate", th.DateTimeType),
                th.Property("customCartridges", th.StringType),
                th.Property(
                    "customerListLink",
                    th.ObjectType(
                        th.Property("customerListId", th.StringType),
                    ),
                ),
                th.Property("displayName", LOCALIZED),
                th.Property("id", th.StringType),
                th.Property("inDeletion", th.BooleanType),
                th.Property("lastModified", th.DateTimeType),
                th.Property("siteCatalogId", th.StringType),
                th.Property("storefrontStatus", th.StringType),
            )
        ),
    ),
]

PRICE_BOOK_ENTRY_PROPERTIES: list[th.Property] = [
    th.Property("priceBookId", th.StringType),
    th.Property(
        "priceTables",
        th.ArrayType(
            th.ObjectType(
                th.Property(
                    "tiers",
                    th.ArrayType(
                        th.ObjectType(
                            th.Property(
                                "amount",
                                th.ObjectType(
                                    th.Property("currencyMnemonic", th.StringType),
                                    th.Property("value", th.NumberType),
                                ),
                            ),
                            th.Property("quantity", th.IntegerType),
                            th.Property("type", th.StringType),
                        )
                    ),
                ),
                th.Property("validFrom", ANY_OBJECT),
            )
        ),
    ),
    th.Property("productId", th.StringType),
]

CUSTOMER_GROUP_PROPERTIES: list[th.Property] = [
    th.Property("description", th.StringType),
    th.Property("id", th.StringType),
    th.Property("inDeletion", th.BooleanType),
    th.Property("memberCount", th.IntegerType),
    th.Property(
        "rule",
        th.ObjectType(
            th.Property("description", th.StringType),
        ),
    ),
    th.Property("type", th.StringType),
]

ORDER_PROPERTIES: list[th.Property] = [
    th.Property("adjustedMerchandizeTotalTax", th.NumberType),
    th.Property("adjustedShippingTotalTax", th.NumberType),
    th.Property("affiliatePartnerId", th.StringType),
    th.Property("affiliatePartnerName", th.StringType),
    th.Property(
        "billingAddress",
        th.ObjectType(
            th.Property("address1", th.StringType),
            th.Property("address2", th.StringType),
            th.Property("city", th.StringType),
            th.Property("companyName", th.StringType),
            th.Property("countryCode", th.StringType),
            th.Property("firstName", th.StringType),
            th.Property("fullName", th.StringType),
            th.Property("jobTitle", th.StringType),
            th.Property("lastName", th.StringType),
            th.Property("phone", th.StringType),
            th.Property("postBox", th.StringType),
            th.Property("postalCode", th.StringType),
            th.Property("salutation", th.StringType),
            th.Property("secondName", th.StringType),
            th.Property("stateCode", th.StringType),
            th.Property("suffix", th.StringType),
            th.Property("suite", th.StringType),
            th.Property("title", th.StringType),
        ),
    ),
    th.Property(
        "bonusDiscountLineItems",
        th.ArrayType(
            th.ObjectType(
                th.Property(
                    "bonusProducts",
                    th.ArrayType(
                        th.ObjectType(
                            th.Property("productId", th.StringType),
                            th.Property("productName", th.StringType),
                        )
                    ),
                ),
                th.Property("couponCode", th.StringType),
                th.Property("id", th.StringType),
                th.Property("maxBonusItems", th.IntegerType),
                th.Property("promotionId", th.StringType),
            )
        ),
    ),
    th.Property("businessType", th.StringType),
    th.Property("cancelCode", th.StringType),
    th.Property("cancelDescription", th.StringType),
    th.Property("channelType", th.StringType),
    th.Property("confirmationStatus", th.StringType),
    th.Property(
        "couponItems",
        th.ArrayType(
            th.ObjectType(
                th.Property("code", th.StringType),
                th.Property("couponItemId", th.StringType),
                th.Property("statusCode", th.StringType),
                th.Property("valid", th.BooleanType),
            )
        ),
    ),
    th.Property("createdBy", th.StringType),
    th.Property("creationDate", th.DateTimeType),
    th.Property("currency", th.StringType),
    th.Property(
        "customerInfo",
        th.ObjectType(
            th.Property("customerId", th.StringType),
            th.Property("customerName", th.StringType),
            th.Property("customerNo", th.StringType),
            th.Property("email", th.StringType),
            th.Property("guest", th.BooleanType),
        ),
    ),
    th.Property("customerLocale", th.StringType),
    th.Property("customerOrderReference", th.StringType),
    th.Property("exportStatus", th.StringType),
    th.Property("externalOrderNo", th.StringType),
    th.Property("externalOrderStatus", th.StringType),
    th.Property("externalOrderText", th.StringType),
    th.Property(
        "giftCertificateItems",
        th.ArrayType(
            th.ObjectType(
                th.Property("basePrice", th.NumberType),
                th.Property("giftCertificateItemId", th.StringType),
                th.Property("giftCertificateMerchantId", th.StringType),
                th.Property("grossPrice", th.NumberType),
                th.Property("itemText", th.StringType),
                th.Property("message", th.StringType),
                th.Property("netPrice", th.NumberType),
                th.Property("recipientEmail", th.StringType),
                th.Property("recipientName", th.StringType),
                th.Property("senderName", th.StringType),
                th.Property("shipmentId", th.StringType),
                th.Property("tax", th.NumberType),
                th.Property("taxBasis", th.NumberType),
            )
        ),
    ),
    th.Property("globalPartyId", th.StringType),
    th.Property("invoiceNo", th.StringType),
    th.Property("lastModified", th.DateTimeType),
    th.Property("merchandizeTotalTax", th.NumberType),
    th.Property("orderNo", th.StringType),
    th.Property(
        "orderPriceAdjustments",
        th.ArrayType(
            th.ObjectType(
                th.Property(
                    "abTestSegment",
                    th.ObjectType(
                        th.Property("segmentId", th.StringType),
                        th.Property("testId", th.StringType),
                    ),
                ),
                th.Property(
                    "appliedDiscount",
                    th.ObjectType(
                        th.Property("amount", th.NumberType),
                        th.Property("percentage", th.NumberType),
                        th.Property("priceBookId", th.StringType),
                        th.Property("type", th.StringType),
                    ),
                ),
                th.Property("basePrice", th.NumberType),
                th.Property("campaignId", th.StringType),
                th.Property("couponCode", th.StringType),
                th.Property("createdBy", th.StringType),
                th.Property("creationDate", th.DateTimeType),
                th.Property("custom", th.BooleanType),
                th.Property("grossPrice", th.NumberType),
                th.Property("itemText", th.StringType),
                th.Property("lastModified", th.DateTimeType),
                th.Property("manual", th.BooleanType),
                th.Property("netPrice", th.NumberType),
                th.Property("priceAdjustmentId", th.StringType),
                th.Property("promotionId", th.StringType),
                th.Property("reasonCode", th.StringType),
                th.Property("tax", th.NumberType),
                th.Property("taxBasis", th.NumberType),
            )
        ),
    ),
    th.Property("orderTotal", th.NumberType),
    th.Property(
        "paymentInstruments",
        th.ArrayType(
            th.ObjectType(
                th.Property("bankRoutingNumber", th.StringType),
                th.Property(
                    "fraudDecisions",
                    th.ObjectType(
                        th.Property("postAuthorization", th.StringType),
                        th.Property("preAuthorization", th.StringType),
                    ),
                ),
                th.Property("maskedGiftCertificateCode", th.StringType),
                th.Property(
                    "paymentCard",
                    th.ObjectType(
                        th.Property("cardType", th.StringType),
                        th.Property("creditCardExpired", th.BooleanType),
                        th.Property("creditCardToken", th.StringType),
                        th.Property("expirationMonth", th.IntegerType),
                        th.Property("expirationYear", th.IntegerType),
                        th.Property("holder", th.StringType),
                        th.Property("issueNumber", th.StringType),
                        th.Property("maskedNumber", th.StringType),
                        th.Property("numberLastDigits", th.StringType),
                        th.Property("validFromMonth", th.IntegerType),
                        th.Property("validFromYear", th.IntegerType),
                    ),
                ),
                th.Property(
                    "paymentDetails",
                    th.ObjectType(
                        th.Property("accountHolderName", th.StringType),
                        th.Property("bin", th.StringType),
                        th.Property("brand", th.StringType),
                        th.Property("dpanLast4", th.StringType),
                        th.Property("expirationMonth", th.IntegerType),
                        th.Property("expirationYear", th.IntegerType),
                        th.Property("fundingType", th.StringType),
                        th.Property("issuingCountry", th.StringType),
                        th.Property("last4", th.StringType),
                        th.Property("payerAccountCountry", th.StringType),
                        th.Property("payerAccountId", th.StringType),
                        th.Property("payerEmail", th.StringType),
                        th.Property("payerPhone", th.StringType),
                        th.Property("paymentCategory", th.StringType),
                        th.Property("token", th.StringType),
                        th.Property("tokenType", th.StringType),
                        th.Property("type", th.StringType),
                        th.Property("walletType", th.StringType),
                    ),
                ),
                th.Property("paymentInstrumentId", th.StringType),
                th.Property("paymentMethodId", th.StringType),
                th.Property(
                    "paymentTransaction",
                    th.ObjectType(
                        th.Property("amount", th.NumberType),
                        th.Property(
                            "authorizationStatus",
                            th.ObjectType(
                                th.Property("code", th.StringType),
                                th.Property("message", th.StringType),
                                th.Property("status", th.IntegerType),
                            ),
                        ),
                        th.Property(
                            "transactionDetails",
                            th.ObjectType(
                                th.Property("approvalCode", th.StringType),
                                th.Property("avsResult", th.StringType),
                                th.Property("cvcResult", th.StringType),
                                th.Property("deferredDays", th.IntegerType),
                                th.Property("electronicCommerceIndicator", th.StringType),
                                th.Property("gatewayFraudDecision", th.StringType),
                                th.Property("installmentCount", th.IntegerType),
                                th.Property("processorResponseText", th.StringType),
                                th.Property("reasonCode", th.StringType),
                                th.Property("scaExemptionApplied", th.StringType),
                                th.Property("scaExemptionRequested", th.StringType),
                                th.Property("schemeTransactionId", th.StringType),
                                th.Property("threeDSAuthenticationValue", th.StringType),
                                th.Property("threeDSFlow", th.StringType),
                                th.Property("threeDSResult", th.StringType),
                                th.Property("threeDSTransactionId", th.StringType),
                                th.Property("threeDSVersion", th.StringType),
                            ),
                        ),
                        th.Property("transactionId", th.StringType),
                    ),
                ),
            )
        ),
    ),
    th.Property("paymentStatus", th.StringType),
    th.Property("placeDate", th.DateTimeType),
    th.Property(
        "productItems",
        th.ArrayType(
            th.ObjectType(
                th.Property("adjustedTax", th.NumberType),
                th.Property("basePrice", th.NumberType),
                th.Property("bonusDiscountLineItemId", th.StringType),
                th.Property("bonusProductLineItem", th.BooleanType),
                th.Property("brand", th.StringType),
                th.Property("bundledProductItems", th.ArrayType(ANY_OBJECT)),
                th.Property("externalLineItemStatus", th.StringType),
                th.Property("externalLineItemText", th.StringType),
                th.Property("gift", th.BooleanType),
                th.Property("giftMessage", th.StringType),
                th.Property("grossPrice", th.NumberType),
                th.Property("inventoryId", th.StringType),
                th.Property("itemId", th.StringType),
                th.Property("itemText", th.StringType),
                th.Property("minOrderQuantity", th.NumberType),
                th.Property("netPrice", th.NumberType),
                th.Property(
                    "optionItems",
                    th.ArrayType(
                        th.ObjectType(
                            th.Property("basePrice", th.NumberType),
                            th.Property("gift", th.BooleanType),
                            th.Property("grossPrice", th.NumberType),
                            th.Property("itemText", th.StringType),
                            th.Property("netPrice", th.NumberType),
                            th.Property("optionId", th.StringType),
                            th.Property("optionValueId", th.StringType),
                            th.Property(
                                "priceAdjustments",
                                th.ArrayType(
                                    th.ObjectType(
                                        th.Property("abTestSegment", ANY_OBJECT),
                                        th.Property("appliedDiscount", ANY_OBJECT),
                                        th.Property("basePrice", th.NumberType),
                                        th.Property("campaignId", th.StringType),
                                        th.Property("couponCode", th.StringType),
                                        th.Property("createdBy", th.StringType),
                                        th.Property("creationDate", th.DateTimeType),
                                        th.Property("custom", th.BooleanType),
                                        th.Property("grossPrice", th.NumberType),
                                        th.Property("itemText", th.StringType),
                                        th.Property("lastModified", th.DateTimeType),
                                        th.Property("manual", th.BooleanType),
                                        th.Property("netPrice", th.NumberType),
                                        th.Property("priceAdjustmentId", th.StringType),
                                        th.Property("promotionId", th.StringType),
                                        th.Property("reasonCode", th.StringType),
                                        th.Property("tax", th.NumberType),
                                        th.Property("taxBasis", th.NumberType),
                                    )
                                ),
                            ),
                            th.Property("productId", th.StringType),
                            th.Property("tax", th.NumberType),
                            th.Property("taxBasis", th.NumberType),
                        )
                    ),
                ),
                th.Property("position", th.NumberType),
                th.Property(
                    "priceAdjustments",
                    th.ArrayType(
                        th.ObjectType(
                            th.Property(
                                "abTestSegment",
                                th.ObjectType(
                                    th.Property("segmentId", th.StringType),
                                    th.Property("testId", th.StringType),
                                ),
                            ),
                            th.Property(
                                "appliedDiscount",
                                th.ObjectType(
                                    th.Property("amount", th.NumberType),
                                    th.Property("percentage", th.NumberType),
                                    th.Property("priceBookId", th.StringType),
                                    th.Property("type", th.StringType),
                                ),
                            ),
                            th.Property("basePrice", th.NumberType),
                            th.Property("campaignId", th.StringType),
                            th.Property("couponCode", th.StringType),
                            th.Property("createdBy", th.StringType),
                            th.Property("creationDate", th.DateTimeType),
                            th.Property("custom", th.BooleanType),
                            th.Property("grossPrice", th.NumberType),
                            th.Property("itemText", th.StringType),
                            th.Property("lastModified", th.DateTimeType),
                            th.Property("manual", th.BooleanType),
                            th.Property("netPrice", th.NumberType),
                            th.Property("priceAdjustmentId", th.StringType),
                            th.Property("promotionId", th.StringType),
                            th.Property("reasonCode", th.StringType),
                            th.Property("tax", th.NumberType),
                            th.Property("taxBasis", th.NumberType),
                        )
                    ),
                ),
                th.Property("priceAfterItemDiscount", th.NumberType),
                th.Property("priceAfterOrderDiscount", th.NumberType),
                th.Property("productId", th.StringType),
                th.Property(
                    "productListItem",
                    th.ObjectType(
                        th.Property("id", th.StringType),
                        th.Property("priority", th.IntegerType),
                        th.Property(
                            "product",
                            th.ObjectType(
                                th.Property("productId", th.StringType),
                                th.Property("productName", th.StringType),
                            ),
                        ),
                        th.Property(
                            "productList",
                            th.ObjectType(
                                th.Property("description", th.StringType),
                                th.Property("name", th.StringType),
                                th.Property("public", th.BooleanType),
                                th.Property("type", th.StringType),
                            ),
                        ),
                        th.Property("public", th.BooleanType),
                        th.Property("purchasedQuantity", th.NumberType),
                        th.Property("quantity", th.NumberType),
                        th.Property("type", th.StringType),
                    ),
                ),
                th.Property("productName", th.StringType),
                th.Property("quantity", th.NumberType),
                th.Property("shipmentId", th.StringType),
                th.Property("shippingItemId", th.StringType),
                th.Property("stepQuantity", th.NumberType),
                th.Property("tax", th.NumberType),
                th.Property("taxBasis", th.NumberType),
                th.Property(
                    "taxItems",
                    th.ArrayType(
                        th.ObjectType(
                            th.Property("id", th.StringType),
                            th.Property("rate", th.NumberType),
                            th.Property("value", th.NumberType),
                        )
                    ),
                ),
                th.Property("taxRate", th.NumberType),
            )
        ),
    ),
    th.Property("productSubTotal", th.NumberType),
    th.Property("productTotal", th.NumberType),
    th.Property("remoteHost", th.StringType),
    th.Property(
        "shipments",
        th.ArrayType(
            th.ObjectType(
                th.Property("adjustedMerchandizeTotalTax", th.NumberType),
                th.Property("adjustedShippingTotalTax", th.NumberType),
                th.Property("gift", th.BooleanType),
                th.Property("giftMessage", th.StringType),
                th.Property("merchandizeTotalTax", th.NumberType),
                th.Property("productSubTotal", th.NumberType),
                th.Property("productTotal", th.NumberType),
                th.Property("shipmentId", th.StringType),
                th.Property("shipmentNo", th.StringType),
                th.Property("shipmentTotal", th.NumberType),
                th.Property(
                    "shippingAddress",
                    th.ObjectType(
                        th.Property("address1", th.StringType),
                        th.Property("address2", th.StringType),
                        th.Property("city", th.StringType),
                        th.Property("companyName", th.StringType),
                        th.Property("countryCode", th.StringType),
                        th.Property("firstName", th.StringType),
                        th.Property("fullName", th.StringType),
                        th.Property("jobTitle", th.StringType),
                        th.Property("lastName", th.StringType),
                        th.Property("phone", th.StringType),
                        th.Property("postBox", th.StringType),
                        th.Property("postalCode", th.StringType),
                        th.Property("salutation", th.StringType),
                        th.Property("secondName", th.StringType),
                        th.Property("stateCode", th.StringType),
                        th.Property("suffix", th.StringType),
                        th.Property("suite", th.StringType),
                        th.Property("title", th.StringType),
                    ),
                ),
                th.Property(
                    "shippingMethod",
                    th.ObjectType(
                        th.Property("id", th.StringType),
                    ),
                ),
                th.Property("shippingStatus", th.StringType),
                th.Property("shippingTotal", th.NumberType),
                th.Property("shippingTotalTax", th.NumberType),
                th.Property("taxTotal", th.NumberType),
                th.Property("trackingNumber", th.StringType),
            )
        ),
    ),
    th.Property(
        "shippingItems",
        th.ArrayType(
            th.ObjectType(
                th.Property("adjustedTax", th.NumberType),
                th.Property("basePrice", th.NumberType),
                th.Property("grossPrice", th.NumberType),
                th.Property("itemId", th.StringType),
                th.Property("itemText", th.StringType),
                th.Property("netPrice", th.NumberType),
                th.Property(
                    "priceAdjustments",
                    th.ArrayType(
                        th.ObjectType(
                            th.Property(
                                "abTestSegment",
                                th.ObjectType(
                                    th.Property("segmentId", th.StringType),
                                    th.Property("testId", th.StringType),
                                ),
                            ),
                            th.Property(
                                "appliedDiscount",
                                th.ObjectType(
                                    th.Property("amount", th.NumberType),
                                    th.Property("percentage", th.NumberType),
                                    th.Property("priceBookId", th.StringType),
                                    th.Property("type", th.StringType),
                                ),
                            ),
                            th.Property("basePrice", th.NumberType),
                            th.Property("campaignId", th.StringType),
                            th.Property("couponCode", th.StringType),
                            th.Property("createdBy", th.StringType),
                            th.Property("creationDate", th.DateTimeType),
                            th.Property("custom", th.BooleanType),
                            th.Property("grossPrice", th.NumberType),
                            th.Property("itemText", th.StringType),
                            th.Property("lastModified", th.DateTimeType),
                            th.Property("manual", th.BooleanType),
                            th.Property("netPrice", th.NumberType),
                            th.Property("priceAdjustmentId", th.StringType),
                            th.Property("promotionId", th.StringType),
                            th.Property("reasonCode", th.StringType),
                            th.Property("tax", th.NumberType),
                            th.Property("taxBasis", th.NumberType),
                        )
                    ),
                ),
                th.Property("priceAfterItemDiscount", th.NumberType),
                th.Property("shipmentId", th.StringType),
                th.Property("tax", th.NumberType),
                th.Property("taxBasis", th.NumberType),
                th.Property("taxRate", th.NumberType),
                th.Property("type", th.StringType),
            )
        ),
    ),
    th.Property("shippingStatus", th.StringType),
    th.Property("shippingTotal", th.NumberType),
    th.Property("shippingTotalTax", th.NumberType),
    th.Property("siteId", th.StringType),
    th.Property("sourceCode", th.StringType),
    th.Property("sourceCodeGroupId", th.StringType),
    th.Property("status", th.StringType),
    th.Property("taxTotal", th.NumberType),
    th.Property("taxation", th.StringType),
    th.Property("customAttributes", ANY_OBJECT),
]
