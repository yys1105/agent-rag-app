from pydantic import BaseModel, Field


class ChatMessage(BaseModel):
    role: str = Field(pattern="^(system|user|assistant|tool)$")
    content: str


class ChatRequest(BaseModel):
    message: str
    history: list[ChatMessage] = Field(default_factory=list)


class ToolTrace(BaseModel):
    name: str
    input: str
    output: str


class SourceSnippet(BaseModel):
    source: str
    content: str
    score: float | None = None


class ChatResponse(BaseModel):
    answer: str
    tool_traces: list[ToolTrace] = Field(default_factory=list)
    sources: list[SourceSnippet] = Field(default_factory=list)

