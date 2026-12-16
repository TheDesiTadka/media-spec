# Conceptual Mapping: Python

*Status: Conceptual mapping only (no SDK library is claimed in `media-spec`).*

## 1. Data Models & Validation

- Use `pydantic` v2 (`BaseModel`) or `dataclasses` with `jsonschema.Draft202012Validator`.
- Validate manifests and provider payloads before persisting or serving to clients.

## 2. Example Model (Dataclass)

```python
from dataclasses import dataclass, field
from typing import Any, Dict, Optional

@dataclass(frozen=True)
class MediaItem:
    id: str
    provider_id: str
    title: str
    detail_url: str
    content_type: str = "video"
    description: str = ""
    thumbnail_url: str = ""
    duration_seconds: Optional[int] = None
    extensions: Dict[str, Any] = field(default_factory=dict)
```

## 3. Progressive Search

- Use `asyncio.as_completed(...)` or `async def search_stream(...) -> AsyncIterator[dict]` yielding `SearchResponse` payloads as each provider task resolves.
