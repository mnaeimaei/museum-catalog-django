#[ProjectName]/backend/myapp/serializers/artifact_list_item_dto.py

from dataclasses import dataclass
from uuid import UUID


@dataclass(frozen=True, slots=True)
class ArtifactListItemDto:
    id: UUID
    category: str
    title: str
    accession_number: str