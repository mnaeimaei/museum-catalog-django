
#[ProjectName]/backend/myapp/xml_models/artifacts_document_xml.py


from dataclasses import dataclass, field
from typing import List

from .artifact_xml import ArtifactXml


@dataclass(slots=True)
class ArtifactsDocumentXml:
    items: List[ArtifactXml] = field(default_factory=list)