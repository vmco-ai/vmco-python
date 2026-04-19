# Changelog

## 0.2.0 — 2026-04-19

### Added
- **DeepSeek** as first-class provider type (`provider_type="deepseek"`).
  Native support for `deepseek-chat` (V3.2) and `deepseek-reasoner` (R1) via
  api.deepseek.com. OpenAI-compatible wire format.
- **Negative markup** support in `add_key()`. `markup` range now `-100` to
  `+100`. Negative = discount below base cost — useful for free-tier credits
  where you want to undercut the market while still earning credits.
- **Custom per-key pricing** via `custom_pricing` kwarg on `add_key()`.
  Format: `{"model-id": {"input": $/1M, "output": $/1M}}`. Required for
  `custom` provider models that aren't in the global pricing registry.
  Optional for native providers to override global prices.
- **Promo codes** on `VMCO.register()` via new `promo_code` kwarg.
  `PHUNT2026` → +1000 bonus credits (~$10) on signup, expires 2026-06-11.

### Changed
- `add_key()` signature: `custom_pricing: dict | None = None` (kwarg-only).
- `register()` signature: `promo_code: str | None = None` (kwarg-only).
- README rewritten with 3 examples (standard, discount, self-hosted custom).
- Model list updated: OpenAI reasoning models (o1/o3/o4-mini) now excluded
  from default discovery (tier-restricted); available via explicit opt-in.

### Infrastructure
- 8 smoke tests (up from 5) including signature checks for new kwargs.

## 0.1.0 — 2026-04-13

Initial release.

- OpenAI SDK-compatible chat via `base_url="https://api.vmco.ai/v1"`.
- Marketplace features: `balance()`, `usage()`, `earnings()`,
  `transactions()`, `keys()`, `add_key()`, `referral()`, `buy_credits()`.
- Static `VMCO.register()` for account creation.
- CI on Python 3.9 – 3.13.
- MIT license.
