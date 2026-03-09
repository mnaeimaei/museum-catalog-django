from pathlib import Path
from uuid import UUID, uuid4

from myapp.infrastructureRepositories import XmlArtifactRepository


class TestEnvironment:
    # Adjust if your real structure differs
    ARTIFACTS_XML_FILE = (
        Path(__file__).resolve().parents[3]
        / "backend"
        / "myapp"
        / "infrastructure"
        / "data"
        / "artifacts.xml"
    )


class TestArtifactXmlFileRepository:
    def test_single_finds_existing_record_by_id(self) -> None:
        repo = XmlArtifactRepository(str(TestEnvironment.ARTIFACTS_XML_FILE))

        artifact = repo.single(UUID("1b0f6b9d-9f2e-4b1e-8f7e-7a7e4d7f0b6a"))

        assert artifact is not None
        assert artifact.title == "The Fjord at Dawn"
        assert artifact.category == "Painting"
        assert artifact.accession_number == "ACC-2026-0001"
        assert artifact.editions
        assert len(artifact.editions) == 2

    def test_single_returns_none_when_id_not_found(self) -> None:
        repo = XmlArtifactRepository(str(TestEnvironment.ARTIFACTS_XML_FILE))

        artifact = repo.single(uuid4())

        assert artifact is None

    def test_where_filters_by_title(self) -> None:
        repo = XmlArtifactRepository(str(TestEnvironment.ARTIFACTS_XML_FILE))

        actual = repo.where(
            lambda a: a.title.lower() == "bronze runner"
        )

        assert len(actual) == 1
        assert str(actual[0].id) == "2c9c2f4d-7a91-4f2e-8d0b-1e8a5a0d3a4f"

    def test_where_with_order_by_orders_artifacts(self) -> None:
        repo = XmlArtifactRepository(str(TestEnvironment.ARTIFACTS_XML_FILE))

        actual = repo.where_ordered(
            lambda a: a.category.lower() in {"painting", "sculpture"},
            lambda artifacts: sorted(artifacts, key=lambda a: a.title),
        )

        assert actual
        # "Bronze Runner" should come before "The Fjord at Dawn"
        assert actual[0].title == "Bronze Runner"

    def test_get_by_category_returns_matching(self) -> None:
        repo = XmlArtifactRepository(str(TestEnvironment.ARTIFACTS_XML_FILE))

        actual = repo.get_by_category("Manuscript")

        assert len(actual) == 1
        assert actual[0].title == "Mariner’s Log, 1887"

    def test_get_by_accession_number_returns_matching(self) -> None:
        repo = XmlArtifactRepository(str(TestEnvironment.ARTIFACTS_XML_FILE))

        actual = repo.get_by_accession_number("ACC-2026-0007")

        assert len(actual) == 1
        assert actual[0].title == "Coastal Survey Chart"

    def test_get_edition_returns_edition_when_it_belongs_to_artifact(self) -> None:
        repo = XmlArtifactRepository(str(TestEnvironment.ARTIFACTS_XML_FILE))

        artifact_id = UUID("2c9c2f4d-7a91-4f2e-8d0b-1e8a5a0d3a4f")  # Bronze Runner
        edition_id = UUID("6a2f9d0c-1b7e-4c5a-8e2d-0f9a1c2b3d4e")   # v2.1

        edition = repo.get_edition(artifact_id, edition_id)

        assert edition is not None
        assert edition.version == "2.1"
        assert edition.language == "en-US"
        assert edition.display_label == "Bronze Runner — Gallery Label v2.1"
        assert edition.artifact_guid == artifact_id

    def test_get_edition_returns_none_when_edition_does_not_exist(self) -> None:
        repo = XmlArtifactRepository(str(TestEnvironment.ARTIFACTS_XML_FILE))

        artifact_id = UUID("2c9c2f4d-7a91-4f2e-8d0b-1e8a5a0d3a4f")

        edition = repo.get_edition(artifact_id, uuid4())

        assert edition is None