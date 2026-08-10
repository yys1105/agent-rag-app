import type { SourceSnippet } from "../types/chat";

interface SourceListProps {
  sources: SourceSnippet[];
}

export function SourceList({ sources }: SourceListProps) {
  if (sources.length === 0) {
    return null;
  }
  return (
    <div className="source-list">
      {sources.map((source, index) => (
        <details key={`${source.source}-${index}`}>
          <summary>{source.source}{source.score !== null ? ` · score ${source.score}` : ""}</summary>
          <p>{source.content}</p>
        </details>
      ))}
    </div>
  );
}
