import { apiFetch } from "./client";
import type { ChatMessage, ChatResponse } from "../types/chat";

export function sendChatMessage(message: string, history: ChatMessage[]) {
  return apiFetch<ChatResponse>("/api/chat", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ message, history }),
  });
}
