from app.core.config import Settings
from app.llm.factory import get_chat_provider
from app.llm.deepseek import DeepSeekProvider
from app.llm.tokenhub import TokenHubProvider


def test_factory_returns_deepseek_provider():
    settings = Settings(llm_provider="deepseek", deepseek_api_key="test-key")

    provider = get_chat_provider(settings)

    assert isinstance(provider, DeepSeekProvider)


def test_factory_returns_tokenhub_provider():
    settings = Settings(llm_provider="tokenhub", tokenhub_api_key="test-key", tokenhub_base_url="https://tokenhub.example.com")

    provider = get_chat_provider(settings)

    assert isinstance(provider, TokenHubProvider)
