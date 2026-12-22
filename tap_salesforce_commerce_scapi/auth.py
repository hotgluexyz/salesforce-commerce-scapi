"""OAuth2 client-credentials authentication for SCAPI (Account Manager)."""

from __future__ import annotations

from hotglue_singer_sdk.authenticators import OAuthAuthenticator, SingletonMeta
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

    @classmethod
    def create_for_stream(cls, stream) -> SCAPIAuthenticator:
        """Create an authenticator bound to stream."""
        return cls(stream=stream, auth_endpoint=TOKEN_URL)
