"""The original split functions that started this repo"""

from collections.abc import Callable, Container, Iterable, Reversible


def split[T](
    iterable: Iterable[T],
    /,
    separator: T | Container[T] | Callable[[T], bool] | None = None,
    *,
    max_splits: int | None = None,
    keep_empty: bool | None = None,
):
    """"""
    if isinstance(iterable, (str, bytes)):
        pass  # Defer to built-in methods as appropriate

    predicate = separator

    result: list[list[T]] = []
    current: list[T] = []

    it = iter(iterable)

    for x in iterable:
        if predicate(x):
            result.append(current)
            if len(result) == max_splits:
                result.append(list(iterable))
                break
            current = []
        else:
            current.append(x)

    if not keep_empty:
        return [seq for seq in result if len(seq) > 0]
    return result


def rsplit(
    reversible,
    /,
    separator=None,
    *,
    max_splits=None,
    keep_empty=None,
):
    ...


def iter_split(
    iterable,
    /,
    separator=None,
    *,
    max_splits=None,
    keep_empty=None,
):
    ...


def iter_rsplit(
    reversible,
    /,
    separator=None,
    *,
    max_splits=None,
    keep_empty=None,
):
    ...
