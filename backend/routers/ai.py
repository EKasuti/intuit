from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from llm import LLMError, ask_llm

router = APIRouter(prefix="/api", tags=["ai"])


class AskRequest(BaseModel):
    prompt: str = Field(min_length=1, max_length=2000)


class AskResponse(BaseModel):
    answer: str


@router.post("/ask", response_model=AskResponse)
async def ask(body: AskRequest):
    try:
        return AskResponse(answer=await ask_llm(body.prompt))
    except LLMError as e:
        raise HTTPException(status_code=e.status_code, detail=e.message) from e
