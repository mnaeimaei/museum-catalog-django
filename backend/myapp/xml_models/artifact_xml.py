
#[ProjectName]/backend/myapp/xml_models/artifact_xml.py


from dataclasses import dataclass, field
from uuid import UUID
from typing import List

from .artifact_edition_xml import ArtifactEditionXml


@dataclass(slots=True)
class ArtifactXml:
    id: UUID
    category: str = ""
    title: str = ""
    description: str = ""
    accession_number: str = ""
    editions: List[ArtifactEditionXml] = field(default_factory=list)