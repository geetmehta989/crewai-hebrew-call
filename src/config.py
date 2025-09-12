import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    litellm_model: str = os.getenv("LITELLM_MODEL", "gpt-4o-mini")
    litellm_api_base: str | None = os.getenv("LITELLM_API_BASE")
    litellm_api_key: str | None = os.getenv("LITELLM_API_KEY")
    litellm_max_tokens: int = int(os.getenv("LITELLM_MAX_TOKENS", "512"))
    litellm_temperature: float = float(os.getenv("LITELLM_TEMPERATURE", "0.2"))

    whisper_model: str = os.getenv("WHISPER_MODEL", "small")

    output_dir: str = os.getenv("OUTPUT_DIR", "./data/outputs")
    lang_he: str = os.getenv("LANG_HE", "he")

settings = Settings()
