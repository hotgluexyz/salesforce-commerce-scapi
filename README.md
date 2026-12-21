# tap-salesforce-commerce-scapi

A [Singer](https://www.singer.io/) tap for **Salesforce Commerce Cloud**, built on the Salesforce Commerce API (**SCAPI**) and [hotglue-singer-sdk](https://github.com/hotgluexyz/HotglueSingerSDK). It replaces the OCAPI-based `tap-salesforce-commerce`.

## Authentication

SCAPI uses OAuth2 **client credentials** against Account Manager. The tap requests a token (`https://account.demandware.com/dwsso/oauth2/access_token`, `client_secret_post`) with the scope `SALESFORCE_COMMERCE_API:<instance_id>` plus the scopes below, and asks for a new one shortly before it expires (about 30 minutes, no refresh token).

The API client must be allowed these scopes: `sfcc.catalogs`, `sfcc.products`, `sfcc.inventory-lists`, `sfcc.price-books`, `sfcc.sites`, `sfcc.orders.rw`, `sfcc.customerlists.rw`, `sfcc.customergroups.rw` (the list is `SCAPI_SCOPES` in `auth.py`). The tap only reads, but it requests the `.rw` variants for orders and customers because those are what the API client was granted; token requests fail with `invalid_scope` if the client lacks one.

## Configuration

| Setting | Required | Description |
| ------- | -------- | ----------- |
| `client_id` | yes | Account Manager API client ID. |
| `client_secret` | yes | Account Manager API client secret (sensitive). |
| `short_code` | yes | SCAPI short code: the first label of `https://<short_code>.api.commercecloud.salesforce.com`. |
| `instance_id` | yes | Realm and instance, e.g. `zyjq_001`. The organization ID is `f_ecom_<instance_id>`. |
| `site_ids` | no | Sites to sync, as a list or a comma-separated string. Default: all sites. |
| `inventory_list_ids` | no | Inventory lists to sync, as a list or comma-separated string. There is no discovery: with none configured the inventory streams emit nothing. |
| `start_date` | no | Earliest modification date for incremental streams (`orders`, `customers`). |
| `page_size` | no | Records per request, default 200 (capped at each endpoint's maximum). |

```json
{
  "client_id": "YOUR_CLIENT_ID",
  "client_secret": "YOUR_CLIENT_SECRET",
  "short_code": "ibxwve2p",
  "instance_id": "zyjq_001",
  "site_ids": "RefArch,RefArchGlobal",
  "inventory_list_ids": "inventory_m"
}
```

Never commit real credentials (`config.json` is git-ignored). The Hotglue connect-UI definition for these settings is [`connector/available_entity.json`](connector/available_entity.json).

## Streams

| Stream | SCAPI endpoint | Parent | Primary key | Sync |
| ------ | -------------- | ------ | ----------- | ---- |
| `sites` | `GET site/sites /sites` (+ detail per site) | | `id` | full |
| `catalogs` | `GET product/catalogs /catalogs` | | `id` | full |
| `catalogs_by_id` | `GET /catalogs/{catalogId}` | `catalogs` | `id` | full |
| `categories` | `GET /catalogs/{catalogId}/categories` | `catalogs` | `catalogId`, `id` | full |
| `product_search` | `POST product/products /product-search?siteId=` | `sites` | `siteId`, `id` | full |
| `products` | `GET /products/{productId}` | `product_search` | `id` | full |
| `product_variations` | `GET /products/{masterId}/variations` (masters only) | `product_search` | `masterProductId`, `productId` | full |
| `price_books` | `POST product/price-books /price-book-search` | | `id` | full |
| `price_book_entries` | `GET /price-books/{id}/price-book-entries` | `price_books` | `priceBookId`, `productId` | full |
| `inventory_lists` | `GET product/inventory-lists /inventory-lists/{id}` | config | `id` | full |
| `product_inventory_records` | `GET /inventory-lists/{id}/product-inventory-records/{productId}` | `product_search` | `inventoryListId`, `productId` | full |
| `orders` | `GET checkout/orders /orders?siteId=` | `sites` | `siteId`, `orderNo` | incremental `lastModified` |
| `customer_groups` | `GET customer/customers /customer-groups?siteId=` (+ detail) | `sites` | `siteId`, `id` | full |
| `customers` | `POST /customer-lists/{customerListId}/customer-search` | `sites` | `customerListId`, `customerNo` | incremental `lastModified` |

Behavior worth knowing:

- **No "list products" endpoint.** Product ids come from `product_search`, so `products`, `product_variations` and `product_inventory_records` fan out per product (a product listed by several sites is fetched once). Product data is full-table because `ats`, price and stock change without changing `lastModified`.
- **Pagination** is `limit`/`offset` with the response `total`; endpoints that omit `total` (orders) stop on a short page. Page size is capped per endpoint (customer groups: 50).
- **Not found** on per-product lookups (inventory records) is skipped; a misconfigured inventory list id fails the run.
- **Custom attributes** (`c_*`) are instance specific, so they are collected into a `customAttributes` object instead of becoming columns.
- **Incremental** streams send `lastModifiedDateFrom` (orders) or filter client side (customers) from the saved bookmark or `start_date`; the boundary is inclusive.
- Rate limiting (429) and 5xx responses are retried with backoff by the SDK; a 401 refreshes the token and retries.
- Out of scope compared with the OCAPI tap: `product_ids` and `site_local_info` have no SCAPI equivalent; customer addresses, order notes and availability are not implemented.

## Installation and usage

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -e .
tap-salesforce-commerce-scapi --config config.json --discover > catalog.json
tap-salesforce-commerce-scapi --config config.json --catalog catalog.json --state state.json
```

Settings can also come from the environment with `--config=ENV` (see `.env.example`).

## Development

```bash
pip install pytest requests-mock ruff mypy types-requests
pytest                      # offline tests (HTTP is mocked)
ruff check . && ruff format --check . && mypy tap_salesforce_commerce_scapi
```

`scripts/seed_scapi.py` creates `HGTEST-` customers, a customer group and (when the client has the `.rw` product, catalog, inventory and price-book scopes) products, a price book and an inventory list on a test instance.

## License

MIT, see `LICENSE`.
