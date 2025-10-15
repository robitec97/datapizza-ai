from datapizza.clients.openrouter import OpenRouterClient


def test_openrouter_client_headers():
    client = OpenRouterClient(
        api_key="test-key",
        model="openrouter/auto",
        referer="https://example.com",
        app_name="Datapizza Test",
        extra_headers={"X-Test": "1"},
    )

    assert client.base_url == "https://openrouter.ai/api/v1"
    assert client.default_headers == {
        "HTTP-Referer": "https://example.com",
        "X-Title": "Datapizza Test",
        "X-Test": "1",
    }
