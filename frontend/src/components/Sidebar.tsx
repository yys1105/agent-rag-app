import type { ChangeEvent } from "react";
import type { DocumentSummary } from "../types/documents";

interface SidebarProps {
  documents: DocumentSummary[];
  uploading: boolean;
  onUpload: (file: File) => Promise<void>;
}

export function Sidebar({ documents, uploading, onUpload }: SidebarProps) {
  async function handleChange(event: ChangeEvent<HTMLInputElement>) {
    const file = event.target.files?.[0];
    if (!file) {
      return;
    }
    await onUpload(file);
    event.target.value = "";
  }

  return (
    <aside className="sidebar">
      <div>
        <h2>Provider</h2>
        <p>DeepSeek first, TokenHub ready</p>
      </div>
      <div>
        <h2>Tools</h2>
        <ul>
          <li>Time</li>
          <li>Calculator</li>
          <li>Knowledge Search</li>
        </ul>
      </div>
      <div>
        <h2>Knowledge</h2>
        <label className="upload-button">
          {uploading ? "Uploading" : "Upload"}
          <input accept=".txt,.md,.pdf" disabled={uploading} onChange={handleChange} type="file" />
        </label>
        <ul className="documents">
          {documents.map((document) => (
            <li key={document.name}>{document.name}</li>
          ))}
        </ul>
      </div>
    </aside>
  );
}
