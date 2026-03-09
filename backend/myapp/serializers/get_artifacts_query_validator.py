#[ProjectName]/backend/myapp/serializers/get_artifacts_query_validator.py

from myapp.queries import GetArtifactsQuery


def validate_get_artifacts_query(q: GetArtifactsQuery) -> None:
    if q.page < 1:
        raise ValueError("Page must be >= 1")

    if q.page_size < 1 or q.page_size > 200:
        raise ValueError("PageSize must be between 1 and 200")

    allowed_sort = {
        "title",
        "category",
        "accession_number",
        "accessionnumber",
    }

    if q.sort.lower() not in allowed_sort:
        raise ValueError(
            "Sort must be one of: title, category, accession_number"
        )

    direction = q.direction.lower()

    if direction not in {"asc", "desc"}:
        raise ValueError("Direction must be 'asc' or 'desc'")