
from typing import TYPE_CHECKING, Any, Dict, Optional

from typing_extensions import Self

from ..connections import get_connection
from ..exceptions import IllegalOperation
from ..index_base import IndexBase
from ..utils import UsingType
from .mapping import Mapping
from .search import Search
from .update_by_query import UpdateByQuery

if TYPE_CHECKING:
    from elastic_transport import ObjectApiResponse

    from ... import Elasticsearch


class IndexTemplate:
    def __init__(
        self,
        name: str,
        template: str,
        index: Optional["Index"] = None,
        order: Optional[int] = None,
        **kwargs: Any,
    ):
        if index is None:
            self._index = Index(template, **kwargs)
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

    def save(self, using: Optional[UsingType] = None) -> "ObjectApiResponse[Any]":
        pass


class ComposableIndexTemplate:
    def __init__(
        self,
        name: str,
        template: str,
        index: Optional["Index"] = None,
        priority: Optional[int] = None,
        **kwargs: Any,
    ):
        if index is None:
            self._index = Index(template, **kwargs)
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

    def save(self, using: Optional[UsingType] = None) -> "ObjectApiResponse[Any]":
        pass


class Index(IndexBase):
    _using: UsingType

    if TYPE_CHECKING:

        def get_or_create_mapping(self) -> Mapping: ...

    def __init__(self, name: str, using: UsingType = "default"):
        """
        :arg name: name of the index
        :arg using: connection alias to use, defaults to ``'default'``
        """
        super().__init__(name, Mapping, using=using)

    def _get_connection(self, using: Optional[UsingType] = None) -> "Elasticsearch":
        if self._name is None:
            raise ValueError("You cannot perform API calls on the default index.")
        return get_connection(using or self._using)

    connection = property(_get_connection)

    def as_template(
        self,
        template_name: str,
        pattern: Optional[str] = None,
        order: Optional[int] = None,
    ) -> IndexTemplate:
        pass

    def as_composable_template(
        self,
        template_name: str,
        pattern: Optional[str] = None,
        priority: Optional[int] = None,
    ) -> ComposableIndexTemplate:
        pass

    def load_mappings(self, using: Optional[UsingType] = None) -> None:
        pass

    def clone(
        self, name: Optional[str] = None, using: Optional[UsingType] = None
    ) -> Self:
        pass

    def search(self, using: Optional[UsingType] = None) -> Search:
        """
        Return a :class:`~elasticsearch.dsl.Search` object searching over the
        index (or all the indices belonging to this template) and its
        ``Document``\\s.
        """
        return Search(
            using=using or self._using, index=self._name, doc_type=self._doc_types
        )

    def updateByQuery(self, using: Optional[UsingType] = None) -> UpdateByQuery:
        pass

    def create(
        self, using: Optional[UsingType] = None, **kwargs: Any
    ) -> "ObjectApiResponse[Any]":
        pass

    def is_closed(self, using: Optional[UsingType] = None) -> bool:
        pass

    def save(
        self, using: Optional[UsingType] = None
    ) -> "Optional[ObjectApiResponse[Any]]":
        pass

    def analyze(
        self, using: Optional[UsingType] = None, **kwargs: Any
    ) -> "ObjectApiResponse[Any]":
        pass

    def refresh(
        self, using: Optional[UsingType] = None, **kwargs: Any
    ) -> "ObjectApiResponse[Any]":
        pass

    def flush(
        self, using: Optional[UsingType] = None, **kwargs: Any
    ) -> "ObjectApiResponse[Any]":
        """
        Performs a flush operation on the index.

        Any additional keyword arguments will be passed to
        ``Elasticsearch.indices.flush`` unchanged.
        """
        return self._get_connection(using).indices.flush(index=self._name, **kwargs)

    def get(
        self, using: Optional[UsingType] = None, **kwargs: Any
    ) -> "ObjectApiResponse[Any]":
        """
        The get index API allows to retrieve information about the index.

        Any additional keyword arguments will be passed to
        ``Elasticsearch.indices.get`` unchanged.
        """
        return self._get_connection(using).indices.get(index=self._name, **kwargs)

    def open(
        self, using: Optional[UsingType] = None, **kwargs: Any
    ) -> "ObjectApiResponse[Any]":
        pass

    def close(
        self, using: Optional[UsingType] = None, **kwargs: Any
    ) -> "ObjectApiResponse[Any]":
        pass

    def delete(
        self, using: Optional[UsingType] = None, **kwargs: Any
    ) -> "ObjectApiResponse[Any]":
        pass

    def exists(self, using: Optional[UsingType] = None, **kwargs: Any) -> bool:
        """
        Returns ``True`` if the index already exists in elasticsearch.

        Any additional keyword arguments will be passed to
        ``Elasticsearch.indices.exists`` unchanged.
        """
        return bool(
            self._get_connection(using).indices.exists(index=self._name, **kwargs)
        )

    def put_mapping(
        self, using: Optional[UsingType] = None, **kwargs: Any
    ) -> "ObjectApiResponse[Any]":
        pass

    def get_mapping(
        self, using: Optional[UsingType] = None, **kwargs: Any
    ) -> "ObjectApiResponse[Any]":
        """
        Retrieve specific mapping definition for a specific type.

        Any additional keyword arguments will be passed to
        ``Elasticsearch.indices.get_mapping`` unchanged.
        """
        return self._get_connection(using).indices.get_mapping(
            index=self._name, **kwargs
        )

    def get_field_mapping(
        self, using: Optional[UsingType] = None, **kwargs: Any
    ) -> "ObjectApiResponse[Any]":
        pass

    def put_alias(
        self, using: Optional[UsingType] = None, **kwargs: Any
    ) -> "ObjectApiResponse[Any]":
        pass

    def exists_alias(self, using: Optional[UsingType] = None, **kwargs: Any) -> bool:
        pass

    def get_alias(
        self, using: Optional[UsingType] = None, **kwargs: Any
    ) -> "ObjectApiResponse[Any]":
        pass

    def delete_alias(
        self, using: Optional[UsingType] = None, **kwargs: Any
    ) -> "ObjectApiResponse[Any]":
        pass

    def get_settings(
        self, using: Optional[UsingType] = None, **kwargs: Any
    ) -> "ObjectApiResponse[Any]":
        pass

    def put_settings(
        self, using: Optional[UsingType] = None, **kwargs: Any
    ) -> "ObjectApiResponse[Any]":
        pass

    def stats(
        self, using: Optional[UsingType] = None, **kwargs: Any
    ) -> "ObjectApiResponse[Any]":
        pass

    def segments(
        self, using: Optional[UsingType] = None, **kwargs: Any
    ) -> "ObjectApiResponse[Any]":
        pass

    def validate_query(
        self, using: Optional[UsingType] = None, **kwargs: Any
    ) -> "ObjectApiResponse[Any]":
        pass

    def clear_cache(
        self, using: Optional[UsingType] = None, **kwargs: Any
    ) -> "ObjectApiResponse[Any]":
        pass

    def recovery(
        self, using: Optional[UsingType] = None, **kwargs: Any
    ) -> "ObjectApiResponse[Any]":
        pass

    def shard_stores(
        self, using: Optional[UsingType] = None, **kwargs: Any
    ) -> "ObjectApiResponse[Any]":
        pass

    def forcemerge(
        self, using: Optional[UsingType] = None, **kwargs: Any
    ) -> "ObjectApiResponse[Any]":
        pass

    def shrink(
        self, using: Optional[UsingType] = None, **kwargs: Any
    ) -> "ObjectApiResponse[Any]":
        pass
