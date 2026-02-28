"""The original split functions that started this repo"""

from collections.abc import Iterable, Reversible


def split(
    iterable,
    /,
    separator=None,
    *,
    max_splits=None,
    keep_empty=None,
):
    ...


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
