#[ProjectName]/backend/myapp/views_DRF/ArtifactViewSet.py

from __future__ import annotations

from uuid import UUID

from rest_framework import status, viewsets
from rest_framework.request import Request
from rest_framework.response import Response

from myapp.queries import GetArtifactsQuery
from myapp.services import ArtifactService
from myapp.infrastructureRepositories import XmlArtifactRepository


class ArtifactViewSet(viewsets.ViewSet):
    """
    Equivalent of ASP.NET ArtifactsController.
    """

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        # Manual dependency wiring
        xml_path = kwargs.pop("xml_path", None)
        if xml_path is None:
            from django.conf import settings
            xml_path = settings.ARTIFACTS_XML_PATH

        repo = XmlArtifactRepository(xml_path)
        self._service = ArtifactService(repo)

    def list(self, request: Request) -> Response:
        query = GetArtifactsQuery(
            page=int(request.query_params.get("page", 1)),
            page_size=int(request.query_params.get("page_size", 10)),
            title=request.query_params.get("title"),
            accession_number=request.query_params.get("accession_number"),
            sort=request.query_params.get("sort", "title"),
            direction=request.query_params.get("direction", "asc"),
        )

        dto = self._service.get_artifacts(query)

        return Response(
            {
                "page": dto.page,
                "page_size": dto.page_size,
                "total": dto.total,
                "data": [
                    {
                        "id": str(item.id),
                        "category": item.category,
                        "title": item.title,
                        "accession_number": item.accession_number,
                    }
                    for item in dto.data
                ],
            },
            status=status.HTTP_200_OK,
        )

    def retrieve(self, request: Request, pk: str | None = None) -> Response:
        if pk is None:
            return Response({"detail": "Artifact id is required."}, status=status.HTTP_400_BAD_REQUEST)

        dto = self._service.get_by_id(UUID(pk))

        if dto is None:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)

        return Response(
            {
                "id": str(dto.id),
                "category": dto.category,
                "title": dto.title,
                "description": dto.description,
                "accession_number": dto.accession_number,
                "editions": [
                    {
                        "edition_id": str(e.edition_id),
                        "artifact_guid": str(e.artifact_guid),
                        "version": e.version,
                        "language": e.language,
                        "display_label": e.display_label,
                    }
                    for e in dto.editions
                ],
            },
            status=status.HTTP_200_OK,
        )

    def edition(self, request: Request, pk: str | None = None, edition_id: str | None = None) -> Response:
        if pk is None or edition_id is None:
            return Response({"detail": "Artifact id and edition id are required."}, status=status.HTTP_400_BAD_REQUEST)

        dto = self._service.get_edition(UUID(pk), UUID(edition_id))

        if dto is None:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)

        return Response(
            {
                "edition_id": str(dto.edition_id),
                "artifact_guid": str(dto.artifact_guid),
                "version": dto.version,
                "language": dto.language,
                "display_label": dto.display_label,
            },
            status=status.HTTP_200_OK,
        )