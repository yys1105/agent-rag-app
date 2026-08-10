from app.core.config import settings
from app.llm.factory import get_chat_provider
from app.rag.retriever import retriever
from app.schemas.chat import ChatMessage, ChatResponse, SourceSnippet, ToolTrace
from app.tools.calculator_tool import calculate_expression
from app.tools.time_tool import get_current_time


def run_agent(message: str, history: list[ChatMessage]) -> ChatResponse:
    tool_traces: list[ToolTrace] = []
    sources = [SourceSnippet(source=item.source, content=item.content, score=item.score) for item in retriever.search(message)]

    lowered = message.lower()
    if "time" in lowered or "时间" in message:
        output = get_current_time()
        tool_traces.append(ToolTrace(name="get_current_time", input=message, output=output))
    if "calculate" in lowered or "计算" in message:
        expression = message.replace("calculate", "").replace("计算", "").strip()
        output = calculate_expression(expression)
        tool_traces.append(ToolTrace(name="calculate_expression", input=expression, output=output))

    provider = get_chat_provider(settings)
    messages = [item.model_dump() for item in history]
    if sources:
        context = "\n\n".join(f"Source: {item.source}\n{item.content}" for item in sources)
        messages.append({"role": "system", "content": f"Use this knowledge-base context when relevant:\n{context}"})
    if tool_traces:
        trace_context = "\n".join(f"{item.name}: {item.output}" for item in tool_traces)
        messages.append({"role": "system", "content": f"Tool results:\n{trace_context}"})
    messages.append({"role": "user", "content": message})
    answer = provider.chat(messages)
    return ChatResponse(answer=answer, tool_traces=tool_traces, sources=sources)
