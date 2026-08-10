import type { ChatMessage, ChatResponse } from "../types/chat";
import { SourceList } from "./SourceList";
import { ToolTraceList } from "./ToolTrace";

interface MessageListProps {
  messages: ChatMessage[];
  lastResponse: ChatResponse | null;
}

export function MessageList({ messages, lastResponse }: MessageListProps) {
  return (
    <section className="messages" aria-label="Chat messages">
      {messages.length === 0 ? (
        <div className="empty-state">
          <h1>Agent RAG App</h1>
          <p>开始对话、上传知识库文件，或让 Agent 调用工具完成任务。</p>
        </div>
      ) : null}
      {messages.map((message, index) => (
        <article className={`message message-${message.role}`} key={`${message.role}-${index}`}>
          <span>{message.role === "user" ? "You" : "Agent"}</span>
          <p>{message.content}</p>
        </article>
      ))}
      {lastResponse ? (
        <div className="response-details">
          <ToolTraceList traces={lastResponse.tool_traces} />
          <SourceList sources={lastResponse.sources} />
        </div>
      ) : null}
    </section>
  );
}
