#!/bin/env python3

from config.settings import settings
from langchain_openai import ChatOpenAI
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent
from prompt.prompt import SYSTEM_PROMPT
from langchain.chat_models import init_chat_model
from langchain_google_genai import ChatGoogleGenerativeAI

import pprint
import asyncio
import logging
import os

logger = logging.getLogger(__name__)

async def test():
    client = MultiServerMCPClient(
        {
            "test": {
                "transport": settings.mcp_config.transport,
                "url": settings.mcp_config.url,
            }
        }
    )
    tools = await client.get_tools()

    model = {}
    if settings.openai_config.model.startswith("gemini"):
        os.environ["GOOGLE_API_KEY"] = settings.openai_config.api_key
        model = ChatGoogleGenerativeAI(
            model=settings.openai_config.model,
            temperature=0.2,
            max_tokens=1000,
        )
    else:
        model = ChatOpenAI(
            model=settings.openai_config.model,
            temperature=0.2,
            max_tokens=1000,
            api_key=settings.openai_config.api_key,
            base_url=settings.openai_config.base_url,
        )

    agent = create_agent(
        model=model,
        tools=tools,
        system_prompt=SYSTEM_PROMPT,
    )

    logger.info("Making request...")
    input = { "messages": [
        {
            "role": "user",
            "content": "View cluster namespace",
        }
    ]}
    async for chunk in agent.astream(
        input,
        stream_mode="updates",
    ):
        for step, data in chunk.items():
            pprint.pprint(step, indent=4)
            pprint.pprint(data['messages'], indent=4)
            pprint.pprint("--------------------------------------------")

async def main():
    await test()

if __name__ == "__main__":
    asyncio.run(main())
