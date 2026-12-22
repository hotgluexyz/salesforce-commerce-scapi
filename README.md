# tap-salesforce-commerce-scapi

A [Singer](https://www.singer.io/) tap for **Salesforce Commerce Cloud**, built on the Salesforce Commerce API (**SCAPI**) and [hotglue-singer-sdk](https://github.com/hotgluexyz/HotglueSingerSDK). It is the SCAPI successor to the OCAPI-based [`tap-salesforce-commerce`](https://github.com/hotgluexyz/tap-salesforce-commerce).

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
| `site_ids` | no | Sites to sync. JSON config accepts an array or a comma-separated string; environment and Meltano settings use a comma-separated string. Default: all sites. |
| `inventory_list_ids` | no | IDs of Commerce Cloud inventory lists to sync. JSON config accepts an array or a comma-separated string; environment and Meltano settings use a comma-separated string. SCAPI has no inventory-list discovery endpoint, so with none configured the inventory streams emit nothing. |
| `start_date` | no | Earliest modification date for incremental streams (`orders`, `customers`). |
| `page_size` | no | Records per request, default 200 (capped at each endpoint's maximum). |

```json
{
  "client_id": "YOUR_CLIENT_ID",
  "client_secret": "YOUR_CLIENT_SECRET",
  "short_code": "ibxwve2p",
  "instance_id": "zyjq_001",
  "site_ids": ["RefArch", "RefArchGlobal"],
  "inventory_list_ids": ["inventory_m"]
}
```

Never commit real credentials (`config.json` is git-ignored).

## Streams

Each request is sent to:

`https://<short_code>.api.commercecloud.salesforce.com/<api>/v1/organizations/f_ecom_<instance_id><path>`

The **API** column is the SCAPI family (`site/sites`, `product/catalogs`, and so on). The **Path** column is the resource under the organization.

| Stream | API | Path | Parent | Primary key | Sync |
| ------ | --- | ---- | ------ | ----------- | ---- |
| `sites` | `site/sites` | `GET /sites`, then `GET /sites/{id}` | | `id` | full |
| `catalogs` | `product/catalogs` | `GET /catalogs` | | `id` | full |
| `catalogs_by_id` | `product/catalogs` | `GET /catalogs/{catalogId}` | `catalogs` | `id` | full |
| `categories` | `product/catalogs` | `GET /catalogs/{catalogId}/categories` | `catalogs` | `catalogId`, `id` | full |
| `product_search` | `product/products` | `POST /product-search?siteId=` | `sites` | `siteId`, `id` | full |
| `products` | `product/products` | `GET /products/{productId}` | `product_search` | `id` | full |
| `product_variations` | `product/products` | `GET /products/{masterId}/variations` (masters only) | `product_search` | `masterProductId`, `productId` | full |
| `price_books` | `product/price-books` | `POST /price-book-search` | | `id` | full |
| `price_book_entries` | `product/price-books` | `GET /price-books/{id}/price-book-entries` | `price_books` | `priceBookId`, `productId` | full |
| `inventory_lists` | `product/inventory-lists` | `GET /inventory-lists/{id}` | config | `id` | full |
| `product_inventory_records` | `product/inventory-lists` | `GET /inventory-lists/{id}/product-inventory-records/{productId}` | `product_search` | `inventoryListId`, `productId` | full |
| `orders` | `checkout/orders` | `GET /orders?siteId=` | `sites` | `siteId`, `orderNo` | incremental `lastModified` |
| `customer_groups` | `customer/customers` | `GET /customer-groups?siteId=`, then `GET /customer-groups/{id}` | `sites` | `siteId`, `id` | full |
| `customers` | `customer/customers` | `POST /customer-lists/{customerListId}/customer-search` | `sites` | `customerListId`, `customerNo` | incremental `lastModified` |

Behavior worth knowing:

- **No "list products" endpoint.** Product ids come from `product_search`, so `products`, `product_variations` and `product_inventory_records` fan out per product (a product listed by several sites is fetched once). Product data is full-table because `ats`, price and stock change without changing `lastModified`.
- **Pagination** is `limit`/`offset` with the response `total`; endpoints that omit `total` (orders) stop on a short page. Page size is capped per endpoint (customer groups: 50).
- **Not found** on per-product lookups (inventory records) is skipped; a misconfigured inventory list id fails the run.
- **Custom attributes** (`c_*`) are instance specific, so they are collected into a `customAttributes` object instead of becoming columns.
- **Incremental** streams send `lastModifiedDateFrom` (orders) or filter client side (customers) from the saved bookmark or `start_date`; the boundary is inclusive.
- Rate limiting (429) and 5xx responses are retried with backoff by the SDK; a 401 refreshes the token and retries.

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

## License

MIT.
