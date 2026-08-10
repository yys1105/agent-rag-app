from pydantic import BaseModel


class DocumentSummary(BaseModel):
    name: str
    size: int
