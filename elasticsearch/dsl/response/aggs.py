
from typing import TYPE_CHECKING, Any, Dict, Iterator, List, Optional, Union, cast

from ..utils import _R, AttrDict, AttrList
from . import AggResponse, Response

if TYPE_CHECKING:
    from ..aggs import Agg
    from ..field import Field
    from ..search_base import SearchBase


class Bucket(AggResponse[_R]):
    def __init__(
        self,
        aggs: "Agg[_R]",
        search: "SearchBase[_R]",
        data: Dict[str, Any],
        field: Optional["Field"] = None,
    ):
        super().__init__(aggs, search, data)


class FieldBucket(Bucket[_R]):
    def __init__(
        self,
        aggs: "Agg[_R]",
        search: "SearchBase[_R]",
        data: Dict[str, Any],
        field: Optional["Field"] = None,
    ):
        if field:
            data["key"] = field.deserialize(data["key"])
        super().__init__(aggs, search, data, field)


class BucketData(AggResponse[_R]):
    _bucket_class = Bucket
    _buckets: Union[AttrDict[Any], AttrList[Any]]

    def _wrap_bucket(self, data: Dict[str, Any]) -> Bucket[_R]:
        pass

    def __iter__(self) -> Iterator["Agg"]:  # type: ignore[override]
        return iter(self.buckets)

    def __len__(self) -> int:
        return len(self.buckets)

    def __getitem__(self, key: Any) -> Any:
        if isinstance(key, (int, slice)):
            return cast(AttrList[Any], self.buckets)[key]
        return super().__getitem__(key)

    @property
    def buckets(self) -> Union[AttrDict[Any], AttrList[Any]]:
        pass


class FieldBucketData(BucketData[_R]):
    _bucket_class = FieldBucket


class TopHitsData(Response[_R]):
    def __init__(self, agg: "Agg[_R]", search: "SearchBase[_R]", data: Any):
        super(AttrDict, self).__setattr__(
            "meta", AttrDict({"agg": agg, "search": search})
        )
        super().__init__(search, data)
