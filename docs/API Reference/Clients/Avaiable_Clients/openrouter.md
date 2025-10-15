# OpenRouter

```sh
pip install datapizza-ai-clients-openrouter
```

<!-- prettier-ignore -->
::: datapizza.clients.openrouter.OpenRouterClient
    options:
        show_source: false

## Why use OpenRouter?

- Access dozens of providers with a single API key
- Keep using the familiar OpenAI-compatible chat completions interface
- Forward custom headers such as `HTTP-Referer` and `X-Title` required by OpenRouter

## Usage example

```python
import os
from datapizza.clients.openrouter import OpenRouterClient

client = OpenRouterClient(
    api_key=os.environ["OPENROUTER_API_KEY"],
    model="anthropic/claude-3.5-sonnet",
    referer="https://your.app",
    app_name="My Datapizza App",
)

response = client.invoke("Give me a pasta recipe using seasonal vegetables.")
print(response.content)
```
