#[ProjectName]/backend/myapp/serializers/artifact_details_dto.py

from myapp.domainEntities import Artifact, ArtifactEdition
from myapp.serializers import (
    ArtifactListItemDto,
    ArtifactEditionDto,
    ArtifactDetailsDto,
)


def to_list_item_dto(a: Artifact) -> ArtifactListItemDto:
    return ArtifactListItemDto(
        id=a.id,
        category=a.category,
        title=a.title,
        accession_number=a.accession_number,
    )


def to_edition_dto(e: ArtifactEdition) -> ArtifactEditionDto:
    return ArtifactEditionDto(
        edition_id=e.id,
        artifact_guid=e.artifact_guid,
        version=e.version,
        language=e.language,
        display_label=e.display_label,
    )


def to_details_dto(a: Artifact) -> ArtifactDetailsDto:
    return ArtifactDetailsDto(
        id=a.id,
        category=a.category,
        title=a.title,
        description=a.description,
        accession_number=a.accession_number,
        editions=[to_edition_dto(e) for e in a.editions],
    )