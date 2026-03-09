#[ProjectName]/backend/myapp/artifact_mapper/artifact_mapper.py

from myapp.domainEntities.artifact import Artifact, ArtifactEdition
from myapp.xml_models import ArtifactXml, ArtifactEditionXml


def map_edition(xml: ArtifactEditionXml) -> ArtifactEdition:
    return ArtifactEdition(
        id=xml.id,
        artifact_guid=xml.artifact_guid,
        version=xml.version,
        language=xml.language,
        display_label=xml.display_label,
    )


def map_artifact(xml: ArtifactXml) -> Artifact:
    return Artifact(
        id=xml.id,
        category=xml.category,
        title=xml.title,
        description=xml.description,
        accession_number=xml.accession_number,
        editions=[map_edition(e) for e in xml.editions],
    )