import { apiFetch, API_BASE_URL } from "./client";
import type { DocumentSummary } from "../types/documents";

export function listDocuments() {
  return apiFetch<DocumentSummary[]>("/api/documents");
}

export async function uploadDocument(file: File) {
  const data = new FormData();
  data.append("file", file);
  const response = await fetch(`${API_BASE_URL}/api/documents/upload`, {
    method: "POST",
    body: data,
  });
  if (!response.ok) {
    throw new Error(await response.text());
  }
  return response.json() as Promise<DocumentSummary>;
}
