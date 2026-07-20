
from typing import Any, ClassVar, Dict, List, Optional, Tuple, Type

from pydantic import BaseModel, Field, PrivateAttr
from typing_extensions import Annotated, Self, dataclass_transform

from .. import dsl


class ESMeta(BaseModel):

    id: str = ""
    index: str = ""
    primary_term: int = 0
    seq_no: int = 0
    version: int = 0
    score: float = 0


class _BaseModel(BaseModel):
    meta: Annotated[ESMeta, dsl.mapped_field(exclude=True)] = Field(
        default=ESMeta(),
        init=False,
    )


class _BaseESModelMetaclass(type(BaseModel)):  # type: ignore[misc]

    @staticmethod
    def process_annotations(
        metacls: Type["_BaseESModelMetaclass"], annotations: Dict[str, Any]
    ) -> Dict[str, Any]:
        pass

    @staticmethod
    def make_dsl_class(
        metacls: Type["_BaseESModelMetaclass"],
        dsl_class: type,
        pydantic_model: type,
        pydantic_attrs: Optional[Dict[str, Any]] = None,
    ) -> type:
        pass


class BaseESModelMetaclass(_BaseESModelMetaclass):

    def __new__(cls, name: str, bases: Tuple[type, ...], attrs: Dict[str, Any]) -> Any:
        model = super().__new__(cls, name, bases, attrs)
        model._doc = cls.make_dsl_class(cls, dsl.Document, model, attrs)
        return model


class AsyncBaseESModelMetaclass(_BaseESModelMetaclass):

    def __new__(cls, name: str, bases: Tuple[type, ...], attrs: Dict[str, Any]) -> Any:
        model = super().__new__(cls, name, bases, attrs)
        model._doc = cls.make_dsl_class(cls, dsl.AsyncDocument, model, attrs)
        return model


@dataclass_transform(kw_only_default=True, field_specifiers=(Field, PrivateAttr))
class BaseESModel(_BaseModel, metaclass=BaseESModelMetaclass):
    _doc: ClassVar[Type[dsl.Document]]

    def to_doc(self) -> dsl.Document:
        pass

    @classmethod
    def from_doc(cls, dsl_obj: dsl.Document) -> Self:
        pass


@dataclass_transform(kw_only_default=True, field_specifiers=(Field, PrivateAttr))
class AsyncBaseESModel(_BaseModel, metaclass=AsyncBaseESModelMetaclass):
    _doc: ClassVar[Type[dsl.AsyncDocument]]

    def to_doc(self) -> dsl.AsyncDocument:
        pass

    @classmethod
    def from_doc(cls, dsl_obj: dsl.AsyncDocument) -> Self:
        pass
