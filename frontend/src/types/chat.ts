export type ChatRole = "system" | "user" | "assistant" | "tool";

export interface ChatMessage {
  role: ChatRole;
  content: string;
}

export interface ToolTrace {
  name: string;
  input: string;
  output: string;
}

export interface SourceSnippet {
  source: string;
  content: string;
  score: number | null;
}

export interface ChatResponse {
  answer: string;
  tool_traces: ToolTrace[];
  sources: SourceSnippet[];
}
