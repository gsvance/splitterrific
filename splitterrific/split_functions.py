"""The original split functions that started this repo"""

from collections.abc import Callable, Container, Iterable, Iterator, Reversible


def split[T](
    iterable: Iterable[T],
    /,
    *,
    on_element: T | None = None,
    max_splits: int | None = None,
    keep_empty: bool | None = None,
) -> list[list[T]]:
    """"""
    #if isinstance(iterable, (str, bytes)):
    #    pass  # Defer to built-in methods as appropriate

    predicate = lambda e: e == on_element

    result: list[list[T]] = []
    current: list[T] = []

    iterator: Iterator[T] = iter(iterable)

    while True:

        try:
            x = next(iterator)
        except StopIteration:
            break

        if predicate(x):
            result.append(current)
            if len(result) == max_splits:
                result.append(list(iterator))
                break
            current = []
        else:
            current.append(x)

    result.append(current)

    if not keep_empty:
        result = [r for r in result if len(r) > 0]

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
