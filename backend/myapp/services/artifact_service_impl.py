#[ProjectName]/backend/myapp/services/artifact_service_impl.py

from __future__ import annotations

from uuid import UUID

from myapp.application.dtos import (
    GetArtifactsResponseDto,
    ArtifactDetailsDto,
    ArtifactEditionDto,
)
from myapp.application.mappings import (
    to_list_item_dto,
    to_details_dto,
    to_edition_dto,
)
from myapp.application.queries import GetArtifactsQuery
from myapp.application.validators.get_artifacts_query_validator import (
    validate_get_artifacts_query,
)
from myapp.domain.interfaces.artifact_repository import IArtifactRepository


class ArtifactService:
    def __init__(self, repo: IArtifactRepository) -> None:
        self._repo = repo

    def get_artifacts(self, query: GetArtifactsQuery) -> GetArtifactsResponseDto:
        query.normalize()
        validate_get_artifacts_query(query)

        items = self._repo.where(
            lambda a:
                (query.title is None or query.title.lower() in a.title.lower())
                and (
                    query.accession_number is None
                    or query.accession_number.lower() in a.accession_number.lower()
                )
        )

        desc = query.direction.lower() == "desc"

        if query.sort == "title":
            items = sorted(items, key=lambda a: a.title, reverse=desc)
        elif query.sort == "category":
            items = sorted(items, key=lambda a: a.category, reverse=desc)
        elif query.sort in {"accession_number", "accessionnumber"}:
            items = sorted(items, key=lambda a: a.accession_number, reverse=desc)

        total = len(items)

        start = (query.page - 1) * query.page_size
        end = start + query.page_size

        paged = [
            to_list_item_dto(a)
            for a in items[start:end]
        ]

        return GetArtifactsResponseDto(
            page=query.page,
            page_size=query.page_size,
            total=total,
            items=paged,
        )

    def get_by_id(self, id: UUID) -> ArtifactDetailsDto | None:
        artifact = self._repo.single(id)
        return None if artifact is None else to_details_dto(artifact)

    def get_edition(self, artifact_id: UUID, edition_id: UUID) -> ArtifactEditionDto | None:
        edition = self._repo.get_edition(artifact_id, edition_id)
        return None if edition is None else to_edition_dto(edition)