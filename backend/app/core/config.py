import os
from dataclasses import dataclass
from pathlib import Path


def load_dotenv(path: Path = Path(".env")) -> None:
    if not path.exists():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or "=" not in stripped:
            continue
        key, value = stripped.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


@dataclass(slots=True)
class Settings:
    app_env: str = "development"
    llm_provider: str = "deepseek"
    deepseek_api_key: str = ""
    deepseek_base_url: str = "https://api.deepseek.com"
    deepseek_model: str = "deepseek-chat"
    tokenhub_api_key: str = ""
    tokenhub_base_url: str = ""
    tokenhub_model: str = ""
    upload_dir: str = "../data/uploads"
    vectorstore_dir: str = "../data/vectorstore"

    @classmethod
    def from_env(cls) -> "Settings":
        load_dotenv()
        return cls(
            app_env=os.getenv("APP_ENV", "development"),
            llm_provider=os.getenv("LLM_PROVIDER", "deepseek"),
            deepseek_api_key=os.getenv("DEEPSEEK_API_KEY", ""),
            deepseek_base_url=os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com"),
            deepseek_model=os.getenv("DEEPSEEK_MODEL", "deepseek-chat"),
            tokenhub_api_key=os.getenv("TOKENHUB_API_KEY", ""),
            tokenhub_base_url=os.getenv("TOKENHUB_BASE_URL", ""),
            tokenhub_model=os.getenv("TOKENHUB_MODEL", ""),
            upload_dir=os.getenv("UPLOAD_DIR", "../data/uploads"),
            vectorstore_dir=os.getenv("VECTORSTORE_DIR", "../data/vectorstore"),
        )

    def resolved_upload_dir(self) -> Path:
        return Path(self.upload_dir).resolve()

    def resolved_vectorstore_dir(self) -> Path:
        return Path(self.vectorstore_dir).resolve()


settings = Settings.from_env()
