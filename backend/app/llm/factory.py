from app.core.config import Settings
from app.llm.base import ChatProvider
from app.llm.deepseek import DeepSeekProvider
from app.llm.tokenhub import TokenHubProvider


def get_chat_provider(settings: Settings) -> ChatProvider:
    provider = settings.llm_provider.lower().strip()
    if provider == "deepseek":
        return DeepSeekProvider(
            api_key=settings.deepseek_api_key,
            base_url=settings.deepseek_base_url,
            model=settings.deepseek_model,
        )
    if provider == "tokenhub":
        return TokenHubProvider(
            api_key=settings.tokenhub_api_key,
            base_url=settings.tokenhub_base_url,
            model=settings.tokenhub_model,
        )
    raise ValueError(f"Unsupported LLM_PROVIDER: {settings.llm_provider}")
