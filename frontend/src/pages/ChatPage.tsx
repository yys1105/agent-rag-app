import { useEffect, useState } from "react";
import { sendChatMessage } from "../api/chat";
import { listDocuments, uploadDocument } from "../api/documents";
import { Composer } from "../components/Composer";
import { MessageList } from "../components/MessageList";
import { Sidebar } from "../components/Sidebar";
import type { ChatMessage, ChatResponse } from "../types/chat";
import type { DocumentSummary } from "../types/documents";

export function ChatPage() {
  const [messages, setMessages] = useState<ChatMessage[]>([]);
  const [documents, setDocuments] = useState<DocumentSummary[]>([]);
  const [lastResponse, setLastResponse] = useState<ChatResponse | null>(null);
  const [busy, setBusy] = useState(false);
  const [uploading, setUploading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    listDocuments().then(setDocuments).catch((err: Error) => setError(err.message));
  }, []);

  async function handleSend(message: string) {
    setBusy(true);
    setError(null);
    const nextMessages = [...messages, { role: "user" as const, content: message }];
    setMessages(nextMessages);
    try {
      const response = await sendChatMessage(message, messages);
      setLastResponse(response);
      setMessages([...nextMessages, { role: "assistant", content: response.answer }]);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Unknown error");
    } finally {
      setBusy(false);
    }
  }

  async function handleUpload(file: File) {
    setUploading(true);
    setError(null);
    try {
      await uploadDocument(file);
      setDocuments(await listDocuments());
    } catch (err) {
      setError(err instanceof Error ? err.message : "Upload failed");
    } finally {
      setUploading(false);
    }
  }

  return (
    <main className="app-shell">
      <Sidebar documents={documents} uploading={uploading} onUpload={handleUpload} />
      <section className="chat-shell">
        {error ? <div className="error-banner">{error}</div> : null}
        <MessageList messages={messages} lastResponse={lastResponse} />
        <Composer disabled={busy} onSend={handleSend} />
      </section>
    </main>
  );
}
