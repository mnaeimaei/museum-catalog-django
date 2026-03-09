#[ProjectName]/backend/myapp/serializers/artifact_details_dto.py

from dataclasses import dataclass
from uuid import UUID
from typing import Sequence

from .artifact_edition_dto import ArtifactEditionDto


@dataclass(frozen=True, slots=True)
class ArtifactDetailsDto:
    id: UUID
    category: str
    title: str
    description: str
    accession_number: str
    editions: Sequence[ArtifactEditionDto]