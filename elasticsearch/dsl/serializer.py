
from typing import Any

from ..serializer import JSONSerializer
from .utils import AttrList


class AttrJSONSerializer(JSONSerializer):
    def default(self, data: Any) -> Any:
        pass


serializer = AttrJSONSerializer()
