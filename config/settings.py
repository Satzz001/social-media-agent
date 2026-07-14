"""
Central place to load environment variables.
Every client/node imports from here instead of calling os.getenv directly —
keeps credential-loading in one spot, easier to debug and to mock in tests.
"""
import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()  # reads .env in project root


@dataclass(frozen=True)
class ZernioSettings:
    api_key: str = os.getenv("ZERNIO_API_KEY", "")
    base_url: str = "https://zernio.com/api/v1"


ZERNIO = ZernioSettings()