#[ProjectName]/backend/myapp/domainInterfaces/artifact_repository.py

from __future__ import annotations

from typing import List, Optional, Protocol
from uuid import UUID

from myapp.domainEntities import Artifact, ArtifactEdition
from .repository import IRepository



class IArtifactRepository(IRepository[Artifact], Protocol):
    def get_by_category(self, category: str) -> List[Artifact]:
        ...

    def get_by_accession_number(self, accession_number: str) -> List[Artifact]:
        ...

    def get_edition(self, artifact_id: UUID, edition_id: UUID) -> Optional[ArtifactEdition]:
        ...