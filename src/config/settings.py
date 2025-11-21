from pydantic import Field
from pydantic_settings import BaseSettings
from dotenv import load_dotenv
import os
import getpass

class MCPConfig(BaseSettings):
    url: str = Field(
        default="http://127.0.0.1:8000/mcp",
        alias="MCP_URL"
    )
    transport: str = Field(
        default="streamable_http",
        alias="MCP_TRANSPORT"
    )
    timeout: float = Field(
        default=10,
        alias="MCP_TIMEOUT"
    )

class OpenAIConfig(BaseSettings):
    model: str = Field(
        default="gpt-4.1-mini",
        alias="OPENAI_MODEL"
    )
    api_key: str = Field(
        default="",
        alias="OPENAI_API_KEY"
    )
    base_url: str = Field(
        default="https://api.openai.com/v1",
        alias="OPENAI_BASE_URL"
    )

class Settings(BaseSettings):
    log_level: str = Field(
        default="INFO",
        alias="LOG_LEVEL"
    )
    mcp_config: MCPConfig = Field(
        default_factory=MCPConfig,
        alias="MCP_CONFIG"
    )
    openai_config: OpenAIConfig = Field(
        default_factory=OpenAIConfig,
        alias="OPENAI_CONFIG"
    )

load_dotenv()
settings = Settings()

if settings.openai_config.model.startswith("gemini"):
    if "GOOGLE_API_KEY" not in os.environ:
        os.environ["GOOGLE_API_KEY"] = settings.openai_config.api_key
