
from typing import TYPE_CHECKING, Any, Dict, Optional

from typing_extensions import Self

from ..async_connections import get_connection
from ..exceptions import IllegalOperation
from ..index_base import IndexBase
from ..utils import AsyncUsingType
from .mapping import AsyncMapping
from .search import AsyncSearch
from .update_by_query import AsyncUpdateByQuery

if TYPE_CHECKING:
    from elastic_transport import ObjectApiResponse

    from ... import AsyncElasticsearch


class AsyncIndexTemplate:
    def __init__(
        self,
        name: str,
        template: str,
        index: Optional["AsyncIndex"] = None,
        order: Optional[int] = None,
        **kwargs: Any,
    ):
        if index is None:
            self._index = AsyncIndex(template, **kwargs)
        else:
            if kwargs:
                raise ValueError(
                    "You cannot specify options for Index when"
                    " passing an Index instance."
                )
            self._index = index.clone()
            self._index._name = template
        self._template_name = name
        self.order = order

    def __getattr__(self, attr_name: str) -> Any:
        return getattr(self._index, attr_name)

    def to_dict(self) -> Dict[str, Any]:
        d = self._index.to_dict()
        d["index_patterns"] = [self._index._name]
        if self.order is not None:
            d["order"] = self.order
        return d

    async def save(
        self, using: Optional[AsyncUsingType] = None
    ) -> "ObjectApiResponse[Any]":
        pass


class AsyncComposableIndexTemplate:
    def __init__(
        self,
        name: str,
        template: str,
        index: Optional["AsyncIndex"] = None,
        priority: Optional[int] = None,
        **kwargs: Any,
    ):
        if index is None:
            self._index = AsyncIndex(template, **kwargs)
        else:
            if kwargs:
                raise ValueError(
                    "You cannot specify options for Index when"
                    " passing an Index instance."
                )
            self._index = index.clone()
            self._index._name = template
        self._template_name = name
        self.priority = priority

    def __getattr__(self, attr_name: str) -> Any:
        return getattr(self._index, attr_name)

    def to_dict(self) -> Dict[str, Any]:
        d: Dict[str, Any] = {"template": self._index.to_dict()}
        d["index_patterns"] = [self._index._name]
        if self.priority is not None:
            d["priority"] = self.priority
        if self._index._data_stream:
            d["data_stream"] = {}
        return d

    async def save(
        self, using: Optional[AsyncUsingType] = None
    ) -> "ObjectApiResponse[Any]":
        pass


class AsyncIndex(IndexBase):
    _using: AsyncUsingType

    if TYPE_CHECKING:

        def get_or_create_mapping(self) -> AsyncMapping: ...

    def __init__(self, name: str, using: AsyncUsingType = "default"):
        """
        :arg name: name of the index
        :arg using: connection alias to use, defaults to ``'default'``
        """
        super().__init__(name, AsyncMapping, using=using)

    def _get_connection(
        self, using: Optional[AsyncUsingType] = None
    ) -> "AsyncElasticsearch":
        if self._name is None:
            raise ValueError("You cannot perform API calls on the default index.")
        return get_connection(using or self._using)

    connection = property(_get_connection)

    def as_template(
        self,
        template_name: str,
        pattern: Optional[str] = None,
        order: Optional[int] = None,
    ) -> AsyncIndexTemplate:
        pass

    def as_composable_template(
        self,
        template_name: str,
        pattern: Optional[str] = None,
        priority: Optional[int] = None,
    ) -> AsyncComposableIndexTemplate:
        pass

    async def load_mappings(self, using: Optional[AsyncUsingType] = None) -> None:
        pass

    def clone(
        self, name: Optional[str] = None, using: Optional[AsyncUsingType] = None
    ) -> Self:
        pass

    def search(self, using: Optional[AsyncUsingType] = None) -> AsyncSearch:
        """
        Return a :class:`~elasticsearch.dsl.Search` object searching over the
        index (or all the indices belonging to this template) and its
        ``Document``\\s.
        """
        return AsyncSearch(
            using=using or self._using, index=self._name, doc_type=self._doc_types
        )

    def updateByQuery(
        self, using: Optional[AsyncUsingType] = None
    ) -> AsyncUpdateByQuery:
        pass

    async def create(
        self, using: Optional[AsyncUsingType] = None, **kwargs: Any
    ) -> "ObjectApiResponse[Any]":
        pass

    async def is_closed(self, using: Optional[AsyncUsingType] = None) -> bool:
        pass

    async def save(
        self, using: Optional[AsyncUsingType] = None
    ) -> "Optional[ObjectApiResponse[Any]]":
        pass

    async def analyze(
        self, using: Optional[AsyncUsingType] = None, **kwargs: Any
    ) -> "ObjectApiResponse[Any]":
        pass

    async def refresh(
        self, using: Optional[AsyncUsingType] = None, **kwargs: Any
    ) -> "ObjectApiResponse[Any]":
        pass

    async def flush(
        self, using: Optional[AsyncUsingType] = None, **kwargs: Any
    ) -> "ObjectApiResponse[Any]":
        """
        Performs a flush operation on the index.

        Any additional keyword arguments will be passed to
        ``Elasticsearch.indices.flush`` unchanged.
        """
        return await self._get_connection(using).indices.flush(
            index=self._name, **kwargs
        )

    async def get(
        self, using: Optional[AsyncUsingType] = None, **kwargs: Any
    ) -> "ObjectApiResponse[Any]":
        """
        The get index API allows to retrieve information about the index.

        Any additional keyword arguments will be passed to
        ``Elasticsearch.indices.get`` unchanged.
        """
        return await self._get_connection(using).indices.get(index=self._name, **kwargs)

    async def open(
        self, using: Optional[AsyncUsingType] = None, **kwargs: Any
    ) -> "ObjectApiResponse[Any]":
        pass

    async def close(
        self, using: Optional[AsyncUsingType] = None, **kwargs: Any
    ) -> "ObjectApiResponse[Any]":
        pass

    async def delete(
        self, using: Optional[AsyncUsingType] = None, **kwargs: Any
    ) -> "ObjectApiResponse[Any]":
        pass

    async def exists(
        self, using: Optional[AsyncUsingType] = None, **kwargs: Any
    ) -> bool:
        """
        Returns ``True`` if the index already exists in elasticsearch.

        Any additional keyword arguments will be passed to
        ``Elasticsearch.indices.exists`` unchanged.
        """
        return bool(
            await self._get_connection(using).indices.exists(index=self._name, **kwargs)
        )

    async def put_mapping(
        self, using: Optional[AsyncUsingType] = None, **kwargs: Any
    ) -> "ObjectApiResponse[Any]":
        pass

    async def get_mapping(
        self, using: Optional[AsyncUsingType] = None, **kwargs: Any
    ) -> "ObjectApiResponse[Any]":
        """
        Retrieve specific mapping definition for a specific type.

        Any additional keyword arguments will be passed to
        ``Elasticsearch.indices.get_mapping`` unchanged.
        """
        return await self._get_connection(using).indices.get_mapping(
            index=self._name, **kwargs
        )

    async def get_field_mapping(
        self, using: Optional[AsyncUsingType] = None, **kwargs: Any
    ) -> "ObjectApiResponse[Any]":
        pass

    async def put_alias(
        self, using: Optional[AsyncUsingType] = None, **kwargs: Any
    ) -> "ObjectApiResponse[Any]":
        pass

    async def exists_alias(
        self, using: Optional[AsyncUsingType] = None, **kwargs: Any
    ) -> bool:
        pass

    async def get_alias(
        self, using: Optional[AsyncUsingType] = None, **kwargs: Any
    ) -> "ObjectApiResponse[Any]":
        pass

    async def delete_alias(
        self, using: Optional[AsyncUsingType] = None, **kwargs: Any
    ) -> "ObjectApiResponse[Any]":
        pass

    async def get_settings(
        self, using: Optional[AsyncUsingType] = None, **kwargs: Any
    ) -> "ObjectApiResponse[Any]":
        pass

    async def put_settings(
        self, using: Optional[AsyncUsingType] = None, **kwargs: Any
    ) -> "ObjectApiResponse[Any]":
        pass

    async def stats(
        self, using: Optional[AsyncUsingType] = None, **kwargs: Any
    ) -> "ObjectApiResponse[Any]":
        pass

    async def segments(
        self, using: Optional[AsyncUsingType] = None, **kwargs: Any
    ) -> "ObjectApiResponse[Any]":
        pass

    async def validate_query(
        self, using: Optional[AsyncUsingType] = None, **kwargs: Any
    ) -> "ObjectApiResponse[Any]":
        pass

    async def clear_cache(
        self, using: Optional[AsyncUsingType] = None, **kwargs: Any
    ) -> "ObjectApiResponse[Any]":
        pass

    async def recovery(
        self, using: Optional[AsyncUsingType] = None, **kwargs: Any
    ) -> "ObjectApiResponse[Any]":
        pass

    async def shard_stores(
        self, using: Optional[AsyncUsingType] = None, **kwargs: Any
    ) -> "ObjectApiResponse[Any]":
        pass

    async def forcemerge(
        self, using: Optional[AsyncUsingType] = None, **kwargs: Any
    ) -> "ObjectApiResponse[Any]":
        pass

    async def shrink(
        self, using: Optional[AsyncUsingType] = None, **kwargs: Any
    ) -> "ObjectApiResponse[Any]":
        pass
