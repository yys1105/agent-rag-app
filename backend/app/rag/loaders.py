from pathlib import Path


def load_text_file(path: Path) -> str:
    suffix = path.suffix.lower()
    if suffix in {".txt", ".md"}:
        return path.read_text(encoding="utf-8")
    if suffix == ".pdf":
        return "PDF ingestion requires pypdf in the full runtime."
    raise ValueError(f"Unsupported file type: {suffix}")
