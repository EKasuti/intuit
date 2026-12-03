import logging
import os

import openai
from openai import AsyncOpenAI

logger = logging.getLogger(__name__)

TIMEOUT_SECONDS = 10
SYSTEM_PROMPT = "You are a helpful assistant. Keep answers short: one or two sentences."


class LLMError(Exception):
    def __init__(self, status_code: int, message: str):
        super().__init__(message)
        self.status_code = status_code
        self.message = message


async def ask_llm(prompt: str) -> str:
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise LLMError(503, "AI service is not configured.")

    client = AsyncOpenAI(api_key=api_key, timeout=TIMEOUT_SECONDS, max_retries=0)
    try:
        response = await client.responses.create(
            model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
            instructions=SYSTEM_PROMPT,
            input=prompt,
        )
    except openai.APITimeoutError as e:
        logger.warning("LLM timed out: %s", e)
        raise LLMError(504, "AI service timed out.") from e
    except (openai.APIConnectionError, openai.APIStatusError) as e:
        logger.error("LLM unavailable: %s", e)
        raise LLMError(502, "AI service is unavailable.") from e

    return response.output_text
