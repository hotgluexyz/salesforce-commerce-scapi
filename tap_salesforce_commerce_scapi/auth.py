"""OAuth2 client-credentials authentication for SCAPI (Account Manager)."""

from __future__ import annotations

import requests
from hotglue_etl_exceptions import InvalidCredentialsError  # type: ignore[import-untyped]
from hotglue_singer_sdk.authenticators import OAuthAuthenticator, SingletonMeta
from hotglue_singer_sdk.helpers._util import utc_now
from typing_extensions import override

TOKEN_URL = "https://account.demandware.com/dwsso/oauth2/access_token"

# Have to request scopes when getting the token.
SCAPI_SCOPES = (
    "sfcc.catalogs",
    "sfcc.products",
    "sfcc.inventory-lists",
    "sfcc.price-books",
    "sfcc.sites",
    "sfcc.orders.rw",
    "sfcc.customerlists.rw",
    "sfcc.customergroups.rw",
)

# Refresh this many seconds before the token actually expires.
EXPIRY_MARGIN_SECONDS = 120


class SCAPIAuthenticator(OAuthAuthenticator, metaclass=SingletonMeta):
    """Fetches (and re-fetches) a bearer token from Account Manager.

    Client credentials is the only grant this tap supports. Authorization code,
    refresh token, and SLAS shopper login are not implemented.
    """

    @property
    @override
    def oauth_request_body(self) -> dict:
        """Form body for the client credentials token request.

        The client id and client secret are sent in the form body.
        """
        scopes = " ".join((f"SALESFORCE_COMMERCE_API:{self.config['instance_id']}", *SCAPI_SCOPES))
        return {
            "grant_type": "client_credentials",
            "client_id": self.config["client_id"],
            "client_secret": self.config["client_secret"],
            "scope": scopes,
        }

    @override
    def update_access_token(self) -> None:
        request_time = utc_now()
        payload = self.oauth_request_payload
        self.logger.info(
            "Requesting SCAPI access token: POST %s grant_type=%s scope=%s",
            self.auth_endpoint,
            payload["grant_type"],
            payload["scope"],
        )
        response = requests.post(self.auth_endpoint, data=payload, timeout=60)
        self.logger.info("SCAPI token request returned status %s.", response.status_code)
        if response.status_code in (400, 401, 403):
            raise InvalidCredentialsError(
                f"Authentication failed ({response.status_code}): {response.text}"
            )
        response.raise_for_status()
        token = response.json()
        self.access_token = token["access_token"]
        self.expires_in = token.get("expires_in", self._default_expiration)
        self.last_refreshed = request_time
        self.logger.info("Obtained SCAPI access token (expires_in=%s).", self.expires_in)

    @override
    def is_token_valid(self) -> bool:
        """Check if the access token is still valid.
           Tokens last for 30 minutes.
        """
        if self.last_refreshed is None or self.access_token is None:
            return False
        if not self.expires_in:
            return True
        age = (utc_now() - self.last_refreshed).total_seconds()
        return age < self.expires_in - EXPIRY_MARGIN_SECONDS

    @classmethod
    def create_for_stream(cls, stream) -> SCAPIAuthenticator:
        """Create an authenticator bound to stream."""
        return cls(stream=stream, auth_endpoint=TOKEN_URL)
