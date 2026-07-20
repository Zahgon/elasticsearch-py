
from typing import TYPE_CHECKING

from ..faceted_search_base import FacetedResponse, FacetedSearchBase
from ..utils import _R
from .search import AsyncSearch

if TYPE_CHECKING:
    from ..response import Response


class AsyncFacetedSearch(FacetedSearchBase[_R]):
    _s: AsyncSearch[_R]

    async def count(self) -> int:
        pass

    def search(self) -> AsyncSearch[_R]:
        """
        Returns the base Search object to which the facets are added.

        You can customize the query by overriding this method and returning a
        modified search object.
        """
        s = AsyncSearch[_R](doc_type=self.doc_types, index=self.index, using=self.using)
        return s.response_class(FacetedResponse)

    async def execute(self) -> "Response[_R]":
        """
        Execute the search and return the response.
        """
        r = await self._s.execute()
        r._faceted_search = self
        return r
