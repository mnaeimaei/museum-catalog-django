#[ProjectName]/backend/myapp/services/artifact_service.py

from __future__ import annotations

from typing import Protocol
from uuid import UUID

from myapp.serializers import (
    GetArtifactsResponseDto,
    ArtifactDetailsDto,
    ArtifactEditionDto,
)
from myapp.queries import GetArtifactsQuery


class IArtifactService(Protocol):
    def get_artifacts(self, query: GetArtifactsQuery) -> GetArtifactsResponseDto:
        ...

    def get_by_id(self, id: UUID) -> ArtifactDetailsDto | None:
        ...

    def get_edition(self, artifact_id: UUID, edition_id: UUID) -> ArtifactEditionDto | None:
        ...