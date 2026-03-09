#[ProjectName]/backend/myapp/serializers/get_artifacts_response_dto.py

from dataclasses import dataclass
from typing import Sequence

from .artifact_list_item_dto import ArtifactListItemDto


@dataclass(frozen=True, slots=True)
class GetArtifactsResponseDto:
    page: int
    page_size: int
    total: int
    data: Sequence[ArtifactListItemDto]