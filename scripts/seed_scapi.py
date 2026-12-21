"""Seed a SCAPI test instance with HGTEST- data so every stream has rows to sync.

Idempotent: every object is created with PUT (or already-exists is tolerated) and only
HGTEST-* ids are written. Reads credentials from config.json (the tap config).

    python scripts/seed_scapi.py [--config config.json] [--manifest seed_manifest.json]
"""

from __future__ import annotations

import argparse
import json
import sys

import requests

TOKEN_URL = "https://account.demandware.com/dwsso/oauth2/access_token"
SCOPES = (
    "sfcc.catalogs.rw sfcc.products.rw sfcc.inventory-lists.rw sfcc.price-books.rw sfcc.sites "
    "sfcc.orders.rw sfcc.customerlists.rw sfcc.customergroups.rw"
)
SITE = "RefArch"
CUSTOMER_LIST = "RefArch"
CATALOG = "CAT001"


class Seeder:
    def __init__(self, config: dict) -> None:
        self.org = f"f_ecom_{config['instance_id']}"
        self.host = f"https://{config['short_code']}.api.commercecloud.salesforce.com"
        response = requests.post(
            TOKEN_URL,
            data={
                "grant_type": "client_credentials",
                "client_id": config["client_id"],
                "client_secret": config["client_secret"],
                "scope": f"SALESFORCE_COMMERCE_API:{config['instance_id']} {SCOPES}",
            },
            timeout=60,
        )
        if response.status_code != 200:
            sys.exit(
                f"Token request failed (the API client needs all of: {SCOPES}): {response.text}"
            )
        token = response.json()["access_token"]
        self.session = requests.Session()
        self.session.headers["Authorization"] = f"Bearer {token}"
        self.manifest: dict[str, list[str]] = {}
        self.failures = 0

    def put(self, kind: str, api: str, path: str, body: dict | None, ident: str, **params) -> None:
        self.send("PUT", kind, api, path, body, ident, **params)

    def send(self, method, kind, api, path, body, ident, **params) -> None:
        url = f"{self.host}/{api}/v1/organizations/{self.org}{path}"
        response = self.session.request(method, url, json=body, params=params, timeout=60)
        ok = response.status_code < 300 or response.status_code == 409
        print(f"{'ok  ' if ok else 'FAIL'} {response.status_code} {method} {kind} {ident}")
        if not ok:
            self.failures += 1
            print("     ", response.text[:400])
            return
        self.manifest.setdefault(kind, []).append(ident)

    # ------------------------------------------------------------------ data

    def seed(self) -> None:
        self.catalog_data()
        self.price_data()
        self.inventory_data()
        self.customer_data()

    def catalog_data(self) -> None:
        # Catalogs themselves cannot be created through SCAPI, so add a category.
        self.put(
            "category",
            "product/catalogs",
            f"/catalogs/{CATALOG}/categories/HGTEST-CAT",
            {"name": {"default": "HGTEST Category"}, "online": True, "parentCategoryId": "root"},
            f"{CATALOG}/HGTEST-CAT",
        )
        product = {
            "onlineFlag": {"default": True},
            "brand": "HGTEST",
            "taxClassId": "standard",
        }
        self.put(
            "product",
            "product/products",
            "/products/HGTEST-STD-1",
            {**product, "name": {"default": "HGTEST Standard Product"}},
            "HGTEST-STD-1",
        )
        self.put(
            "product",
            "product/products",
            "/products/HGTEST-MASTER-1",
            {
                **product,
                "name": {"default": "HGTEST Master Product"},
                "type": {"master": True},
                "variationAttributes": [
                    {
                        "id": "color",
                        "name": {"default": "Color"},
                        "values": [
                            {"value": "red", "name": {"default": "Red"}},
                            {"value": "blue", "name": {"default": "Blue"}},
                        ],
                    }
                ],
            },
            "HGTEST-MASTER-1",
        )
        for color in ("red", "blue"):
            variant = f"HGTEST-VARIANT-{color.upper()}"
            self.put(
                "product",
                "product/products",
                f"/products/{variant}",
                {
                    **product,
                    "name": {"default": f"HGTEST Variant {color}"},
                    "master": {"masterId": "HGTEST-MASTER-1"},
                    "variationValues": {"color": color},
                },
                variant,
            )
        for product_id in ("HGTEST-STD-1", "HGTEST-MASTER-1"):
            self.put(
                "category_assignment",
                "product/catalogs",
                f"/catalogs/{CATALOG}/categories/HGTEST-CAT/products/{product_id}",
                {},
                f"HGTEST-CAT/{product_id}",
            )

    def price_data(self) -> None:
        self.put(
            "price_book",
            "product/price-books",
            "/price-books/HGTEST-usd",
            {"currencyCode": "USD", "displayName": {"default": "HGTEST USD"}, "online": True},
            "HGTEST-usd",
        )
        for product_id, value in (("HGTEST-STD-1", 19.99), ("HGTEST-VARIANT-RED", 24.5)):
            self.put(
                "price_book_entry",
                "product/price-books",
                f"/price-books/HGTEST-usd/price-book-entries/{product_id}",
                {
                    "priceTables": [
                        {
                            "tiers": [
                                {
                                    "amount": {"currencyMnemonic": "USD", "value": value},
                                    "quantity": 1,
                                    "type": "amount",
                                }
                            ]
                        }
                    ]
                },
                f"HGTEST-usd/{product_id}",
            )

    def inventory_data(self) -> None:
        self.put(
            "inventory_list",
            "product/inventory-lists",
            "/inventory-lists/HGTEST-inventory",
            {"description": "HGTEST inventory list", "defaultInStock": False},
            "HGTEST-inventory",
        )
        for product_id, amount in (("HGTEST-STD-1", 40), ("HGTEST-VARIANT-RED", 7)):
            self.put(
                "inventory_record",
                "product/inventory-lists",
                f"/inventory-lists/HGTEST-inventory/product-inventory-records/{product_id}",
                {"allocation": {"amount": amount}},
                f"HGTEST-inventory/{product_id}",
            )

    def customer_data(self) -> None:
        for number in ("HGTEST-C1", "HGTEST-C2"):
            self.put(
                "customer",
                "customer/customers",
                f"/customer-lists/{CUSTOMER_LIST}/customers/{number}",
                {
                    "customerNo": number,
                    "firstName": "HGTEST",
                    "lastName": number,
                    "email": f"{number.lower()}@hotglue.io",
                    "credentials": {"enabled": True, "login": f"{number.lower()}@hotglue.io"},
                },
                f"{CUSTOMER_LIST}/{number}",
            )
        self.put(
            "customer_group",
            "customer/customers",
            "/customer-groups/HGTEST-group",
            {"type": "static", "description": "HGTEST static group"},
            f"{SITE}/HGTEST-group",
            siteId=SITE,
        )
        self.send(
            "PUT",
            "customer_group_member",
            "customer/customers",
            "/customer-groups/HGTEST-group/members",
            None,
            "HGTEST-group/members",
            siteId=SITE,
            customerNos="HGTEST-C1,HGTEST-C2",
        )

    def order_data(self) -> None:
        """Create an order. Not part of seed(): POST /orders answers 401 for this client."""
        address = {
            "firstName": "HGTEST",
            "lastName": "Order",
            "address1": "1 Test St",
            "city": "Boston",
            "postalCode": "02110",
            "stateCode": "MA",
            "countryCode": "us",
            "phone": "6175550100",
        }
        order = {
            "currency": "USD",
            "orderTotal": 22.0,
            "taxTotal": 1.0,
            "billingAddress": address,
            "paymentInstruments": [{"paymentMethodId": "CREDIT_CARD"}],
            "productItems": [
                {
                    "productId": "HGTEST-STD-1",
                    "quantity": 1,
                    "basePrice": 19.99,
                    "grossPrice": 20.99,
                    "netPrice": 19.99,
                    "tax": 1.0,
                    "shipmentId": "me",
                }
            ],
            "shipments": [
                {
                    "shipmentId": "me",
                    "shippingMethod": {"id": "SHIP-001"},
                    "shippingAddress": address,
                    "shippingTotal": 1.0,
                    "taxTotal": 0.0,
                }
            ],
        }
        self.send("POST", "order", "checkout/orders", "/orders", order, "HGTEST order", siteId=SITE)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", default="config.json")
    parser.add_argument("--manifest", default="seed_manifest.json")
    args = parser.parse_args()
    with open(args.config) as handle:
        seeder = Seeder(json.load(handle))
    seeder.seed()
    with open(args.manifest, "w") as handle:
        json.dump(seeder.manifest, handle, indent=2)
    print(f"{seeder.failures} failure(s); manifest written to {args.manifest}")
    return 1 if seeder.failures else 0


if __name__ == "__main__":
    sys.exit(main())
