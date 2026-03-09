#[ProjectName]/backend/myapp/serializers/artifact_edition_dto.py

from dataclasses import dataclass
from uuid import UUID


@dataclass(frozen=True, slots=True)
class ArtifactEditionDto:
    edition_id: UUID
    artifact_guid: UUID
    version: str
    language: str
    display_label: str