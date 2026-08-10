import type { ToolTrace } from "../types/chat";

interface ToolTraceProps {
  traces: ToolTrace[];
}

export function ToolTraceList({ traces }: ToolTraceProps) {
  if (traces.length === 0) {
    return null;
  }
  return (
    <div className="tool-traces">
      {traces.map((trace, index) => (
        <details key={`${trace.name}-${index}`}>
          <summary>{trace.name}</summary>
          <dl>
            <dt>Input</dt>
            <dd>{trace.input}</dd>
            <dt>Output</dt>
            <dd>{trace.output}</dd>
          </dl>
        </details>
      ))}
    </div>
  );
}
