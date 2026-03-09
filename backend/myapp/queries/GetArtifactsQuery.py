#[ProjectName]/backend/myapp/queries/get_artifacts_query.py




from dataclasses import dataclass


@dataclass(slots=True)
class GetArtifactsQuery:
    page: int = 1
    page_size: int = 10

    title: str | None = None
    accession_number: str | None = None

    sort: str = "title"
    direction: str = "asc"

    def normalize(self) -> None:
        # paging safety + defaults
        if self.page < 1:
            self.page = 1

        if self.page_size < 1:
            self.page_size = 10

        if self.page_size > 200:
            self.page_size = 200

        self.sort = (self.sort or "title").strip().lower()
        self.direction = (self.direction or "asc").strip().lower()

        self.title = None if self.title is None or not self.title.strip() else self.title.strip()
        self.accession_number = (
            None
            if self.accession_number is None or not self.accession_number.strip()
            else self.accession_number.strip()
        )