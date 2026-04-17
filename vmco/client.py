"""VMCO SDK client — marketplace features + OpenAI-compatible chat."""

from __future__ import annotations

from typing import Any

import httpx


class VMCO:
    """VMCO Token Marketplace client.

    For chat completions, use the OpenAI SDK with base_url="https://api.vmco.ai/v1".
    This SDK adds marketplace-specific features: balance, earnings, keys, referral.
    """

    def __init__(
        self,
        api_key: str,
        base_url: str = "https://api.vmco.ai",
        mgmt_url: str = "https://vmco.ai",
        timeout: float = 30.0,
    ):
        self.api_key = api_key
        self.base_url = base_url.rstrip("/")
        self.mgmt_url = mgmt_url.rstrip("/")
        self._client = httpx.Client(timeout=timeout)

    def _headers(self) -> dict:
        return {"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"}

    def _api(self, method: str, path: str, base: str | None = None, **kwargs) -> Any:
        url = f"{base or self.mgmt_url}{path}"
        resp = self._client.request(method, url, headers=self._headers(), **kwargs)
        resp.raise_for_status()
        return resp.json()

    # --- Chat (convenience, use OpenAI SDK for full features) ---

    def chat(self, message: str, model: str = "gpt-4o-mini", **kwargs) -> str:
        """Quick chat completion. Returns response text."""
        data = self._api("POST", "/v1/chat/completions", base=self.base_url, json={
            "model": model,
            "messages": [{"role": "user", "content": message}],
            **kwargs,
        })
        return data["choices"][0]["message"]["content"]

    def models(self, detailed: bool = False) -> list[dict]:
        """List available models."""
        path = "/v1/models?detailed=true" if detailed else "/v1/models"
        return self._api("GET", path, base=self.base_url)["data"]

    # --- Account ---

    def account(self) -> dict:
        return self._api("GET", "/v1/account")

    def balance(self) -> float:
        return self.account()["balance_credits"]

    def usage(self) -> dict:
        return self._api("GET", "/v1/usage")

    def earnings(self) -> dict:
        return self._api("GET", "/v1/usage/earnings")

    def transactions(self, limit: int = 100) -> list[dict]:
        return self._api("GET", f"/v1/transactions?limit={limit}")["data"]

    # --- Provider keys ---

    def keys(self) -> list[dict]:
        return self._api("GET", "/v1/account/keys")["data"]

    def add_key(self, provider_type: str, api_key: str, markup: float = 0, **kwargs) -> dict:
        return self._api("POST", "/v1/account/keys", json={
            "provider_type": provider_type, "api_key": api_key,
            "owner_markup_percent": markup, **kwargs,
        })

    # --- Referral ---

    def referral(self) -> dict:
        return self._api("GET", "/v1/account/referral")

    # --- Payments ---

    def buy_credits(self, amount_usd: float, method: str = "stripe") -> dict:
        return self._api("POST", "/v1/account/buy-credits", json={"amount_usd": amount_usd, "method": method})

    def payment_methods(self) -> list[dict]:
        return self._api("GET", "/v1/account/payment-methods")["methods"]

    # --- Static ---

    @staticmethod
    def register(name: str, email: str | None = None, base_url: str = "https://vmco.ai") -> dict:
        """Register a new account. Returns API key."""
        resp = httpx.post(f"{base_url}/v1/account/register", json={"name": name, "email": email})
        resp.raise_for_status()
        return resp.json()
