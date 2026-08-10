from fastapi import APIRouter
from fastapi.responses import StreamingResponse

from app.agent.graph import run_agent
from app.core.config import settings
from app.llm.factory import get_chat_provider
from app.schemas.chat import ChatRequest, ChatResponse

router = APIRouter(prefix="/api/chat", tags=["chat"])


@router.post("", response_model=ChatResponse)
def chat(request: ChatRequest) -> ChatResponse:
    return run_agent(request.message, request.history)


@router.post("/stream")
async def stream_chat(request: ChatRequest) -> StreamingResponse:
    async def events():
        provider = get_chat_provider(settings)
        messages = [item.model_dump() for item in request.history]
        messages.append({"role": "user", "content": request.message})
        async for token in provider.stream_chat(messages):
            yield f"data: {token}\n\n"
        yield "event: done\ndata: [DONE]\n\n"

    return StreamingResponse(events(), media_type="text/event-stream")
