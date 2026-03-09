#[ProjectName]/backend/myapp/domainInterfaces/repository.py

from __future__ import annotations

from typing import Protocol, TypeVar, Callable, Iterable, Generic, Optional, List
from uuid import UUID

T = TypeVar("T")


class IRepository(Protocol[T]):
    def single(self, id: UUID) -> Optional[T]:
        ...

    def where(self, predicate: Callable[[T], bool]) -> List[T]:
        ...

    def where_ordered(
        self,
        predicate: Callable[[T], bool],
        order_by: Callable[[Iterable[T]], Iterable[T]],
    ) -> List[T]:
        ...