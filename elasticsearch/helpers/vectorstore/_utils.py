
from enum import Enum
from typing import TYPE_CHECKING, List, Union

if TYPE_CHECKING:
    import numpy as np
    import numpy.typing as npt

Matrix = Union[
    List[List[float]], List["npt.NDArray[np.float64]"], "npt.NDArray[np.float64]"
]


class DistanceMetric(str, Enum):

    COSINE = "COSINE"
    DOT_PRODUCT = "DOT_PRODUCT"
    EUCLIDEAN_DISTANCE = "EUCLIDEAN_DISTANCE"
    MAX_INNER_PRODUCT = "MAX_INNER_PRODUCT"


def maximal_marginal_relevance(
    query_embedding: List[float],
    embedding_list: List[List[float]],
    lambda_mult: float = 0.5,
    k: int = 4,
) -> List[int]:
    pass


def _cosine_similarity(X: Matrix, Y: Matrix) -> "npt.NDArray[np.float64]":
    pass


def _raise_missing_mmr_deps_error(parent_error: ModuleNotFoundError) -> None:
    pass
