from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class RetrievedChunk:
    source: str
    content: str
    score: float | None = None


class InMemoryRetriever:
    def __init__(self) -> None:
        self._chunks: list[RetrievedChunk] = []

    def add(self, source: str, chunks: list[str]) -> None:
        self._chunks.extend(RetrievedChunk(source=source, content=chunk, score=None) for chunk in chunks)

    def search(self, query: str, limit: int = 4) -> list[RetrievedChunk]:
        words = {word.lower() for word in query.split() if word.strip()}
        scored: list[RetrievedChunk] = []
        for chunk in self._chunks:
            text = chunk.content.lower()
            score = float(sum(1 for word in words if word in text))
            if score > 0:
                scored.append(RetrievedChunk(chunk.source, chunk.content, score))
        return sorted(scored, key=lambda item: item.score or 0, reverse=True)[:limit]


retriever = InMemoryRetriever()
