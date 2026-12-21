"""SalesforceCommerceSCAPI entry point."""

from __future__ import annotations

from tap_salesforce_commerce_scapi.tap import TapSalesforceCommerceSCAPI

TapSalesforceCommerceSCAPI.cli()
