"""Functions to strip unwanted elements off of an iterable"""

from collections.abc import Iterable, Reversible


def strip(
    reversible,
    /,
    remove=None,
):
    ...


def lstrip(
    iterable,
    /,
    remove=None,
):
    ...


def rstrip(
    reversible,
    /,
    remove=None,
):
    ...
