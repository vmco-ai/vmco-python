# VMCO Python SDK

[![PyPI version](https://img.shields.io/pypi/v/vmco.svg)](https://pypi.org/project/vmco/)
[![Python](https://img.shields.io/pypi/pyversions/vmco.svg)](https://pypi.org/project/vmco/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Website](https://img.shields.io/badge/website-vmco.ai-0F172A.svg)](https://vmco.ai)

Official Python SDK for [**VMCO**](https://vmco.ai) — the LLM token exchange. Contribute API keys for one model, earn credits, spend them on any other. Access GPT-4o, Claude, Gemini, DeepSeek, Llama, and more through one OpenAI-compatible API.

## What is VMCO?

VMCO is a peer-to-peer marketplace for LLM tokens:

- **Token exchange** — your GPT-4o tokens become Claude, Gemini, or DeepSeek tokens
- **Aggregated capacity** — dozens of providers pool keys for unlimited throughput
- **OpenAI SDK compatible** — change two lines of code, works with every OpenAI-compatible tool
- **Earn passive income** — idle API subscriptions become credits when others use them
- **Transparent billing** — every token counted, full transaction history

## Install

```bash
pip install vmco
```

## Quick start

Register an account (free, $5 in credits, no credit card):

```python
from vmco import VMCO

account = VMCO.register(name="my-app", email="you@example.com")
api_key = account["api_key"]  # Save this: "vmco-xxxxxxxx"
```

Or sign up at [vmco.ai/register](https://vmco.ai/register) and grab your key from the dashboard.

Then:

```python
from vmco import VMCO

client = VMCO(api_key="vmco-your-key")

# Quick chat (returns text directly)
answer = client.chat("Explain quantum computing in one sentence")
print(answer)

# Check your balance
print(client.balance(), "credits")  # 1 credit = $0.01

# List all available models
for model in client.models():
    print(model["id"])
```

## OpenAI SDK compatibility

VMCO speaks native OpenAI format — use any OpenAI-compatible library. Just change `base_url` and `api_key`:

```python
from openai import OpenAI

client = OpenAI(
    base_url="https://api.vmco.ai/v1",
    api_key="vmco-your-key",
)

# Use any model — GPT, Claude, Gemini — same API, same code
for model in ["gpt-4o", "claude-sonnet-4-20250514", "gemini-2.5-flash"]:
    r = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": "Hello!"}],
    )
    print(f"{model}: {r.choices[0].message.content}")
```

Streaming, tool calls, JSON mode — all work unchanged.

## Marketplace features

### Earn credits by contributing API keys

```python
client.add_key(
    provider_type="openai",
    api_key="sk-your-openai-key",
    markup=10,  # 10% markup = you earn 110% of base cost
)

# Track earnings
print(client.earnings())
```

### Sub-keys for team / apps

Issue restricted keys via the dashboard at [vmco.ai/keys](https://vmco.ai/keys):
- Per-key budget (credits)
- Allowed models whitelist
- Expiry date
- Main key stays protected

### Referrals

```python
ref = client.referral()
print(f"Share your link: https://vmco.ai/register?ref={ref['code']}")
print(f"Earnings so far: {ref['total_earned']} credits")
```

Earn **10% of platform fees** from referred users for 90 days.

## Full API

```python
client = VMCO(api_key="vmco-...")

# Chat & models
client.chat(message, model="gpt-4o-mini", **openai_kwargs)  # returns text
client.models(detailed=False)                               # list of model dicts

# Account
client.account()                   # full account info
client.balance()                   # credit balance as float
client.usage()                     # usage stats
client.earnings()                  # earnings stats
client.transactions(limit=100)     # transaction history

# Provider keys (earning side)
client.keys()                      # list your provider keys
client.add_key(provider_type, api_key, markup=0, **extra)

# Payments
client.buy_credits(amount_usd, method="stripe")   # create payment session
client.payment_methods()                          # enabled methods

# Referral
client.referral()

# Static: register new account
VMCO.register(name, email=None)
```

## Supported models

28+ models including:

- **OpenAI** — gpt-4o, gpt-4o-mini, gpt-4-turbo, gpt-3.5-turbo
- **Anthropic** — claude-opus-4, claude-sonnet-4, claude-haiku-4-5
- **Google** — gemini-2.5-flash, gemini-2.5-pro
- **Meta** — llama-3.3-70b, llama-3.1-405b (via OpenRouter)
- **DeepSeek** — deepseek-chat, deepseek-reasoner
- **Mistral**, **Cohere**, and any self-hosted OpenAI-compatible endpoint

Full pricing: [vmco.ai/pricing](https://vmco.ai/pricing)

## How it works

1. **Contribute**: add your OpenAI / Anthropic / Google / custom key. Set a markup %.
2. **Earn**: when other users route requests through your key, you earn credits (markup + base cost reimbursement).
3. **Spend**: use credits to access any model — yours or someone else's.

Every request goes through a fallback chain: native provider → cross-provider → custom endpoints → OpenRouter → platform keys. Zero downtime, automatic failover.

## Links

- Website: https://vmco.ai
- API documentation: https://vmco.ai/docs-page
- OpenAPI spec: https://vmco.ai/openapi.json
- Pricing & models: https://vmco.ai/pricing
- Enterprise: https://vmco.ai/enterprise
- Status: https://vmco.ai/status
- Agent discovery: https://vmco.ai/.well-known/ai-marketplace.json

## Support

- Email: [api@vmco.ai](mailto:api@vmco.ai)
- Issues: [github.com/vmco-ai/vmco-python/issues](https://github.com/vmco-ai/vmco-python/issues)

## License

MIT — see [LICENSE](LICENSE).
