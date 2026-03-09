#[ProjectName]/backend/myapp/domainEntities/artifact.py

from dataclasses import dataclass, field
from uuid import UUID
from typing import List


@dataclass(slots=True)
class ArtifactEdition:
    id: UUID
    artifact_guid: UUID
    version: str = ""
    language: str = ""
    display_label: str = ""


@dataclass(slots=True)
class Artifact:
    id: UUID
    category: str = ""
    title: str = ""
    description: str = ""
    accession_number: str = ""
    editions: List[ArtifactEdition] = field(default_factory=list)