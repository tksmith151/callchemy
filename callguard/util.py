from typing import Callable, TypeVar

from callguard.sentinel import MISSING

T = TypeVar("T")


def select(
    *candidates: T,
    check: Callable[[T], bool] = lambda x: x is not MISSING,
) -> T:
    """
    Return the first candidate that satisfies the for which the given check function evaluates to True.

    Args:
        *candidates: A variadic list of values to test.
        check: A predicate function that returns True for acceptable values.
               Defaults to checking for values not equal to `MISSING`.

    Returns:
        The first candidate value that satisfies the check.

    Raises:
        ValueError: If no candidate satisfies the check function.

    Example:
        reference = select(reference, "default string")
    """
    for candidate in candidates:
        if check(candidate):
            return candidate
    raise ValueError("No suitable candidate found.")


def coalesce(
    *thunks: Callable[[], T],
    check: Callable[[T], bool] = lambda x: x is not MISSING,
) -> T:
    """
    Lazily evaluate and return the first result for which the given check function evaluates to True.

    Args:
        *thunks: A variadic list of zero-argument callables that produce values.
        check: A predicate function that returns True for acceptable values.
               Defaults to checking for values not equal to `MISSING`.

    Returns:
        The result from the first thunk whose value satisfies the check.

    Raises:
        ValueError: If no thunk produces a value satisfying the check function.

    Example:
        cached_value = coalesce(
            lambda: cached_value,
            lambda: expensive_call(arg)
        )
    """
    for thunk in thunks:
        if check(result := thunk()):
            return result
    raise ValueError("No suitable result found.")
