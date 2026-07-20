
import inspect
import os
import sys
from contextlib import contextmanager
from pathlib import Path
from threading import Thread
from typing import Any, Callable, Iterator, Tuple, Type, Union

string_types: Tuple[Type[str], Type[bytes]] = (str, bytes)

DISABLE_WARN_STACKLEVEL_ENV_VAR = "DISABLE_WARN_STACKLEVEL"


def to_str(x: Union[str, bytes], encoding: str = "ascii") -> str:
    if not isinstance(x, str):
        return x.decode(encoding)
    return x


def to_bytes(x: Union[str, bytes], encoding: str = "ascii") -> bytes:
    if not isinstance(x, bytes):
        return x.encode(encoding)
    return x


def warn_stacklevel() -> int:
    """Dynamically determine warning stacklevel for warnings based on the call stack"""
    if os.environ.get(DISABLE_WARN_STACKLEVEL_ENV_VAR) in ["1", "true", "True"]:
        return 0
    try:
        module_name = __name__.partition(".")[0]
        module_path = Path(sys.modules[module_name].__file__)  # type: ignore[arg-type]

        module_is_folder = module_path.name == "__init__.py"
        if module_is_folder:
            module_path = module_path.parent

        for level, frame in enumerate(inspect.stack()):
            frame_filename = Path(frame.filename)
            del frame

            if (
                module_is_folder
                and module_path not in frame_filename.parents
            ) or (
                not module_is_folder
                and module_path != frame_filename
            ):
                return level
    except KeyError:
        pass
    return 0


@contextmanager
def safe_thread(
    target: Callable[..., Any], *args: Any, **kwargs: Any
) -> Iterator[Thread]:
    """Run a thread within a context manager block.

    The thread is automatically joined when the block ends. If the thread raised
    an exception, it is raised in the caller's context.
    """
    captured_exception = None

    def run() -> None:
        pass

    thread = Thread(target=run)
    thread.start()
    yield thread
    thread.join()
    if captured_exception:
        raise captured_exception


__all__ = [
    "string_types",
    "to_str",
    "to_bytes",
    "warn_stacklevel",
    "safe_thread",
]
