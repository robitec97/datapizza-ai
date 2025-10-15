# DataPizza AI - OpenRouter Client

A DataPizza AI client that connects to [OpenRouter](https://openrouter.ai), giving you
access to the marketplace of hosted models through the OpenAI-compatible API.

## Installation

```bash
pip install datapizza-ai-clients-openrouter
```

## Quick Start

```python
import os
from datapizza.clients.openrouter import OpenRouterClient

client = OpenRouterClient(
    api_key=os.environ["OPENROUTER_API_KEY"],
    model="openrouter/auto",
    referer="https://your.app",  # Optional but recommended by OpenRouter
    app_name="My Datapizza App",
)

response = client.invoke("Suggest a pizza recipe with seasonal ingredients")
print(response.content)
```

## Why OpenRouter?

- **Unified endpoint** – Access models from Anthropic, Google, Meta, and more with a
  single API key.
- **OpenAI-compatible** – Built on top of the `OpenAILikeClient`, so all tooling and
  structured output features keep working.
- **Custom headers** – Easily set the `HTTP-Referer` and `X-Title` headers recommended
  by OpenRouter, plus any extra headers required for your deployment.

## Advanced Usage

```python
from datapizza.clients.openrouter import OpenRouterClient

client = OpenRouterClient(
    api_key="sk-...",
    model="anthropic/claude-3.5-sonnet",
    system_prompt="You are a helpful assistant.",
    extra_headers={"X-Organization": "datapizza"},
)

for chunk in client.stream("Explain retrieval augmented generation"):
    print(chunk.delta, end="")
```

## Configuration Options

| Parameter | Description | Default |
|-----------|-------------|---------|
| `api_key` | OpenRouter API key | Required |
| `model` | Model identifier from OpenRouter | `openrouter/auto` |
| `base_url` | Override the API endpoint | `https://openrouter.ai/api/v1` |
| `referer` | Value for the `HTTP-Referer` header | `None` |
| `app_name` | Value for the `X-Title` header | `None` |
| `extra_headers` | Additional headers to send | `None` |

