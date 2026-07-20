
import json
import re
from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional, Tuple, Type, Union

from ..dsl.document_base import DocumentBase, InstrumentedExpression, InstrumentedField

FieldType = Union[InstrumentedField, str]
IndexType = Union[Type[DocumentBase], str]
ExpressionType = Any


class ESQL(ABC):

    @staticmethod
    def from_(*indices: IndexType) -> "From":
        pass

    @staticmethod
    def row(**params: ExpressionType) -> "Row":
        pass

    @staticmethod
    def show(item: str) -> "Show":
        pass

    @staticmethod
    def ts(*indices: IndexType) -> "TS":
        pass

    @staticmethod
    def branch() -> "Branch":
        pass


class ESQLBase(ABC):

    def __init__(self, parent: Optional["ESQLBase"] = None):
        self._parent = parent
        self._directives: List["ESQLBase"] = []

    def __repr__(self) -> str:
        return self.render()

    def render(self) -> str:
        pass

    @abstractmethod
    def _render_internal(self) -> str:
        pass

    @staticmethod
    def _format_index(index: IndexType) -> str:
        pass

    @staticmethod
    def _format_id(id: FieldType, allow_patterns: bool = False) -> str:
        pass

    @staticmethod
    def _format_expr(expr: ExpressionType) -> str:
        return (
            json.dumps(expr)
            if not isinstance(expr, (str, InstrumentedExpression))
            else str(expr)
        )

    def _is_forked(self) -> bool:
        pass

    def _add_directive(self, directive: "ESQLBase") -> None:
        pass

    def set(self, **params: ExpressionType) -> "ESQLBase":
        pass

    def change_point(self, value: FieldType) -> "ChangePoint":
        pass

    def completion(
        self, *prompt: ExpressionType, **named_prompt: ExpressionType
    ) -> "Completion":
        pass

    def dissect(self, input: FieldType, pattern: str) -> "Dissect":
        pass

    def drop(self, *columns: FieldType) -> "Drop":
        pass

    def enrich(self, policy: str) -> "Enrich":
        pass

    def eval(self, *columns: ExpressionType, **named_columns: ExpressionType) -> "Eval":
        pass

    def fork(
        self,
        fork1: "Branch",
        fork2: Optional["Branch"] = None,
        fork3: Optional["Branch"] = None,
        fork4: Optional["Branch"] = None,
        fork5: Optional["Branch"] = None,
        fork6: Optional["Branch"] = None,
        fork7: Optional["Branch"] = None,
        fork8: Optional["Branch"] = None,
    ) -> "Fork":
        pass

    def fuse(self, method: Optional[str] = None) -> "Fuse":
        pass

    def grok(self, input: FieldType, pattern: str) -> "Grok":
        pass

    def inline_stats(
        self, *expressions: ExpressionType, **named_expressions: ExpressionType
    ) -> "Stats":
        pass

    def keep(self, *columns: FieldType) -> "Keep":
        pass

    def limit(self, max_number_of_rows: int) -> "Limit":
        pass

    def lookup_join(self, lookup_index: IndexType) -> "LookupJoin":
        pass

    def metrics_info(self) -> "MetricsInfo":
        pass

    def mmr(self, field: FieldType, query_vector: ExpressionType = None) -> "Mmr":
        pass

    def mv_expand(self, column: FieldType) -> "MvExpand":
        pass

    def registered_domain(self, **prefix: ExpressionType) -> "RegisteredDomain":
        pass

    def rename(self, **columns: FieldType) -> "Rename":
        pass

    def rerank(self, *query: ExpressionType, **named_query: ExpressionType) -> "Rerank":
        pass

    def sample(self, probability: float) -> "Sample":
        pass

    def sort(self, *columns: ExpressionType) -> "Sort":
        pass

    def stats(
        self, *expressions: ExpressionType, **named_expressions: ExpressionType
    ) -> "Stats":
        pass

    def ts_info(self) -> "TsInfo":
        pass

    def uri_parts(self, **prefix: ExpressionType) -> "UriParts":
        pass

    def user_agent(self, **prefix: ExpressionType) -> "UserAgent":
        pass

    def where(self, *expressions: ExpressionType) -> "Where":
        pass


class From(ESQLBase):

    command_name = "FROM"

    def __init__(self, *indices: IndexType):
        super().__init__()
        self._indices = indices
        self._metadata_fields: Tuple[FieldType, ...] = tuple()

    def metadata(self, *fields: FieldType) -> "From":
        pass

    def _render_internal(self) -> str:
        pass


class Row(ESQLBase):

    def __init__(self, **params: ExpressionType):
        super().__init__()
        self._params = {
            self._format_id(k): (
                json.dumps(v)
                if not isinstance(v, InstrumentedExpression)
                else self._format_expr(v)
            )
            for k, v in params.items()
        }

    def _render_internal(self) -> str:
        pass


class Show(ESQLBase):

    def __init__(self, item: str):
        super().__init__()
        self._item = item

    def _render_internal(self) -> str:
        pass


class TS(From):

    command_name = "TS"


class Branch(ESQLBase):

    def _render_internal(self) -> str:
        pass


class Set(ESQLBase):

    def __init__(self, **params: ExpressionType):
        super().__init__()
        self._params = {
            self._format_id(k): (
                json.dumps(v)
                if not isinstance(v, InstrumentedExpression)
                else ESQLBase._format_expr(v)
            )
            for k, v in params.items()
        }

    def _render_internal(self) -> str:
        pass


class ChangePoint(ESQLBase):

    def __init__(self, parent: ESQLBase, value: FieldType):
        super().__init__(parent)
        self._value = value
        self._key: Optional[FieldType] = None
        self._type_name: Optional[str] = None
        self._pvalue_name: Optional[str] = None

    def on(self, key: FieldType) -> "ChangePoint":
        pass

    def as_(self, type_name: str, pvalue_name: str) -> "ChangePoint":
        pass

    def _render_internal(self) -> str:
        pass


class Completion(ESQLBase):

    def __init__(
        self, parent: ESQLBase, *prompt: ExpressionType, **named_prompt: ExpressionType
    ):
        if len(prompt) + len(named_prompt) > 1:
            raise ValueError(
                "this method requires either one positional or one keyword argument only"
            )
        super().__init__(parent)
        self._prompt = prompt
        self._named_prompt = named_prompt
        self._inference_id: Optional[str] = None

    def with_(self, inference_id: str) -> "Completion":
        pass

    def _render_internal(self) -> str:
        pass


class Dissect(ESQLBase):

    def __init__(self, parent: ESQLBase, input: FieldType, pattern: str):
        super().__init__(parent)
        self._input = input
        self._pattern = pattern
        self._separator: Optional[str] = None

    def append_separator(self, separator: str) -> "Dissect":
        pass

    def _render_internal(self) -> str:
        pass


class Drop(ESQLBase):

    def __init__(self, parent: ESQLBase, *columns: FieldType):
        super().__init__(parent)
        self._columns = columns

    def _render_internal(self) -> str:
        pass


class Enrich(ESQLBase):

    def __init__(self, parent: ESQLBase, policy: str):
        super().__init__(parent)
        self._policy = policy
        self._match_field: Optional[FieldType] = None
        self._fields: Optional[Tuple[FieldType, ...]] = None
        self._named_fields: Optional[Dict[str, FieldType]] = None

    def on(self, match_field: FieldType) -> "Enrich":
        pass

    def with_(self, *fields: FieldType, **named_fields: FieldType) -> "Enrich":
        pass

    def _render_internal(self) -> str:
        pass


class Eval(ESQLBase):

    def __init__(
        self,
        parent: ESQLBase,
        *columns: ExpressionType,
        **named_columns: ExpressionType,
    ):
        if columns and named_columns:
            raise ValueError(
                "this method supports positional or keyword arguments but not both"
            )
        super().__init__(parent)
        self._columns = columns or named_columns

    def _render_internal(self) -> str:
        pass


class Fork(ESQLBase):

    def __init__(
        self,
        parent: ESQLBase,
        fork1: "Branch",
        fork2: Optional["Branch"] = None,
        fork3: Optional["Branch"] = None,
        fork4: Optional["Branch"] = None,
        fork5: Optional["Branch"] = None,
        fork6: Optional["Branch"] = None,
        fork7: Optional["Branch"] = None,
        fork8: Optional["Branch"] = None,
    ):
        super().__init__(parent)
        self._branches = [fork1, fork2, fork3, fork4, fork5, fork6, fork7, fork8]

    def _render_internal(self) -> str:
        pass


class Fuse(ESQLBase):

    def __init__(self, parent: ESQLBase, method: Optional[str] = None):
        super().__init__(parent)
        self.method = method
        self.by_columns: List[FieldType] = []
        self.options: Dict[str, Any] = {}

    def by(self, *columns: FieldType) -> "Fuse":
        pass

    def with_(self, **options: Any) -> "Fuse":
        pass

    def _render_internal(self) -> str:
        pass


class Grok(ESQLBase):

    def __init__(self, parent: ESQLBase, input: FieldType, pattern: str):
        super().__init__(parent)
        self._input = input
        self._pattern = pattern

    def _render_internal(self) -> str:
        pass


class Keep(ESQLBase):

    def __init__(self, parent: ESQLBase, *columns: FieldType):
        super().__init__(parent)
        self._columns = columns

    def _render_internal(self) -> str:
        pass


class Limit(ESQLBase):

    def __init__(self, parent: ESQLBase, max_number_of_rows: int):
        super().__init__(parent)
        self._max_number_of_rows = max_number_of_rows

    def _render_internal(self) -> str:
        pass


class LookupJoin(ESQLBase):

    def __init__(self, parent: ESQLBase, lookup_index: IndexType):
        super().__init__(parent)
        self._lookup_index = lookup_index
        self._field: Optional[FieldType] = None

    def on(self, field: FieldType) -> "LookupJoin":
        pass

    def _render_internal(self) -> str:
        pass


class MetricsInfo(ESQLBase):

    def __init__(self, parent: ESQLBase):
        super().__init__(parent)

    def _render_internal(self) -> str:
        pass


class Mmr(ESQLBase):

    def __init__(
        self, parent: ESQLBase, field: FieldType, query_vector: ExpressionType
    ):
        super().__init__(parent)
        self._field = field
        self._query_vector = query_vector
        self._max_number_of_rows: Optional[int] = None
        self._lambda: Optional[float] = None

    def mmr_limit(self, max_number_of_rows: int) -> "Mmr":
        pass

    def with_(self, lambda_: float) -> "Mmr":
        pass

    def _render_internal(self) -> str:
        pass


class MvExpand(ESQLBase):

    def __init__(self, parent: ESQLBase, column: FieldType):
        super().__init__(parent)
        self._column = column

    def _render_internal(self) -> str:
        pass


class RegisteredDomain(ESQLBase):

    def __init__(self, parent: ESQLBase, **prefix: ExpressionType):
        super().__init__(parent)
        if len(prefix) != 1:
            raise ValueError("this method requires exactly one keyword argument")
        self._prefix = prefix

    def _render_internal(self) -> str:
        pass


class Rename(ESQLBase):

    def __init__(self, parent: ESQLBase, **columns: FieldType):
        super().__init__(parent)
        self._columns = columns

    def _render_internal(self) -> str:
        pass


class Rerank(ESQLBase):

    def __init__(
        self, parent: ESQLBase, *query: ExpressionType, **named_query: ExpressionType
    ):
        if len(query) + len(named_query) > 1:
            raise ValueError(
                "this method requires either one positional or one keyword argument only"
            )
        super().__init__(parent)
        self._query = query
        self._named_query = named_query
        self._fields: Optional[Tuple[str, ...]] = None
        self._inference_id: Optional[str] = None

    def on(self, *fields: str) -> "Rerank":
        pass

    def with_(self, inference_id: str) -> "Rerank":
        pass

    def _render_internal(self) -> str:
        pass


class Sample(ESQLBase):

    def __init__(self, parent: ESQLBase, probability: float):
        super().__init__(parent)
        self._probability = probability

    def _render_internal(self) -> str:
        pass


class Sort(ESQLBase):

    def __init__(self, parent: ESQLBase, *columns: ExpressionType):
        super().__init__(parent)
        self._columns = columns

    def _render_internal(self) -> str:
        pass


class Stats(ESQLBase):

    command_name = "STATS"

    def __init__(
        self,
        parent: ESQLBase,
        *expressions: ExpressionType,
        **named_expressions: ExpressionType,
    ):
        if expressions and named_expressions:
            raise ValueError(
                "this method supports positional or keyword arguments but not both"
            )
        super().__init__(parent)
        self._expressions = expressions or named_expressions
        self._grouping_expressions: Optional[Tuple[ExpressionType, ...]] = None

    def by(self, *grouping_expressions: ExpressionType) -> "Stats":
        pass

    def _render_internal(self) -> str:
        pass


class InlineStats(Stats):

    command_name = "INLINE STATS"


class TsInfo(ESQLBase):

    def __init__(self, parent: ESQLBase):
        super().__init__(parent)

    def _render_internal(self) -> str:
        pass


class UriParts(ESQLBase):

    def __init__(self, parent: ESQLBase, **prefix: ExpressionType):
        super().__init__(parent)
        if len(prefix) != 1:
            raise ValueError("this method requires exactly one keyword argument")
        self._prefix = prefix

    def _render_internal(self) -> str:
        pass


class UserAgent(ESQLBase):

    def __init__(self, parent: ESQLBase, **prefix: ExpressionType):
        super().__init__(parent)
        if len(prefix) != 1:
            raise ValueError("this method requires exactly one keyword argument")
        self._prefix = prefix
        self._options: Optional[Dict[str, str]] = None

    def with_(self, **options: str) -> "UserAgent":
        pass

    def _render_internal(self) -> str:
        pass


class Where(ESQLBase):

    def __init__(self, parent: ESQLBase, *expressions: ExpressionType):
        super().__init__(parent)
        self._expressions = expressions

    def _render_internal(self) -> str:
        pass


def and_(*expressions: InstrumentedExpression) -> "InstrumentedExpression":
    """Combine two or more expressions with the AND operator."""
    return InstrumentedExpression(" AND ".join([f"({expr})" for expr in expressions]))


def or_(*expressions: InstrumentedExpression) -> "InstrumentedExpression":
    """Combine two or more expressions with the OR operator."""
    return InstrumentedExpression(" OR ".join([f"({expr})" for expr in expressions]))


def not_(expression: InstrumentedExpression) -> "InstrumentedExpression":
    """Negate an expression."""
    return InstrumentedExpression(f"NOT ({expression})")
