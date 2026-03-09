
#[ProjectName]/backend/myapp/xml_models/artifact_edition_xml.py


from dataclasses import dataclass
from uuid import UUID


@dataclass(slots=True)
class ArtifactEditionXml:
    id: UUID
    artifact_guid: UUID
    version: str = ""
    language: str = ""
    display_label: str = ""