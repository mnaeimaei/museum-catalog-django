#[ProjectName]/backend/myapp/urls.py

from django.urls import path
from myapp.views_DRF import ArtifactViewSet


artifact_list = ArtifactViewSet.as_view({
    "get": "list",
})

artifact_detail = ArtifactViewSet.as_view({
    "get": "retrieve",
})

artifact_edition = ArtifactViewSet.as_view({
    "get": "edition",
})

urlpatterns = [
    path("api/artifacts", artifact_list, name="artifact-list"),
    path("api/artifacts/<uuid:pk>", artifact_detail, name="artifact-detail"),
    path("api/artifacts/<uuid:pk>/editions/<uuid:edition_id>", artifact_edition, name="artifact-edition"),
]

