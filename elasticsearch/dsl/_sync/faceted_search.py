
from typing import TYPE_CHECKING

from ..faceted_search_base import FacetedResponse, FacetedSearchBase
from ..utils import _R
from .search import Search

if TYPE_CHECKING:
    from ..response import Response


class FacetedSearch(FacetedSearchBase[_R]):
    _s: Search[_R]

    def count(self) -> int:
        pass

    def search(self) -> Search[_R]:
        """
        Returns the base Search object to which the facets are added.

        You can customize the query by overriding this method and returning a
        modified search object.
        """
        s = Search[_R](doc_type=self.doc_types, index=self.index, using=self.using)
        return s.response_class(FacetedResponse)

    def execute(self) -> "Response[_R]":
        """
        Execute the search and return the response.
        """
        r = self._s.execute()
        r._faceted_search = self
        return r
