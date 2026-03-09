#[ProjectName]/backend/myapp/infrastructureRepositories/xml_artifact_repository.py

from __future__ import annotations

from pathlib import Path
from typing import Callable, Iterable, List, Optional
from uuid import UUID
import xml.etree.ElementTree as ET

from myapp.domainEntities import Artifact, ArtifactEdition
from myapp.domainInterfaces import IArtifactRepository
from myapp.artifact_mapper import map_artifact
from myapp.xml_models import (
    ArtifactXml,
    ArtifactEditionXml,
    ArtifactsDocumentXml,
)

class XmlArtifactRepository(IArtifactRepository):
    def __init__(self, xml_file_path: str) -> None:
        path = Path(xml_file_path)
        if not path.exists():
            raise FileNotFoundError(f"artifacts.xml not found: {xml_file_path}")

        document = self._load_document(path)
        self._artifacts: List[Artifact] = [
            map_artifact(item) for item in (document.items or [])
        ]

    def _load_document(self, path: Path) -> ArtifactsDocumentXml:
        try:
            tree = ET.parse(path)
            root = tree.getroot()
        except ET.ParseError as exc:
            raise ValueError("Invalid artifacts XML format.") from exc

        if root.tag != "artifacts":
            raise ValueError("Invalid artifacts XML format. Root element must be 'artifacts'.")

        items: List[ArtifactXml] = []

        for artifact_el in root.findall("artifact"):
            editions_el = artifact_el.find("editions")
            editions: List[ArtifactEditionXml] = []

            if editions_el is not None:
                for edition_el in editions_el.findall("edition"):
                    editions.append(
                        ArtifactEditionXml(
                            id=UUID(self._text(edition_el, "id")),
                            artifact_guid=UUID(self._text(edition_el, "artifact_guid")),
                            version=self._text(edition_el, "version"),
                            language=self._text(edition_el, "language"),
                            display_label=self._text(edition_el, "display_label"),
                        )
                    )

            items.append(
                ArtifactXml(
                    id=UUID(self._text(artifact_el, "id")),
                    category=self._text(artifact_el, "category"),
                    title=self._text(artifact_el, "title"),
                    description=self._text(artifact_el, "description"),
                    accession_number=self._text(artifact_el, "accession_number"),
                    editions=editions,
                )
            )

        return ArtifactsDocumentXml(items=items)

    @staticmethod
    def _text(parent: ET.Element, tag: str) -> str:
        el = parent.find(tag)
        return (el.text or "").strip() if el is not None and el.text is not None else ""

    def single(self, id: UUID) -> Optional[Artifact]:
        for artifact in self._artifacts:
            if artifact.id == id:
                return artifact
        return None

    def where(self, predicate: Callable[[Artifact], bool]) -> List[Artifact]:
        return [artifact for artifact in self._artifacts if predicate(artifact)]

    def where_ordered(
        self,
        predicate: Callable[[Artifact], bool],
        order_by: Callable[[Iterable[Artifact]], Iterable[Artifact]],
    ) -> List[Artifact]:
        filtered = [artifact for artifact in self._artifacts if predicate(artifact)]
        return list(order_by(filtered))

    def get_by_category(self, category: str) -> List[Artifact]:
        category = (category or "").strip().lower()
        return [
            artifact
            for artifact in self._artifacts
            if artifact.category.lower() == category
        ]

    def get_by_accession_number(self, accession_number: str) -> List[Artifact]:
        accession_number = (accession_number or "").strip().lower()
        return [
            artifact
            for artifact in self._artifacts
            if artifact.accession_number.lower() == accession_number
        ]

    def get_edition(self, artifact_id: UUID, edition_id: UUID) -> Optional[ArtifactEdition]:
        artifact = self.single(artifact_id)
        if artifact is None:
            return None

        for edition in artifact.editions:
            if edition.id == edition_id:
                return edition
        return None