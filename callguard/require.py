from typing import Callable


class RequirementError(Exception):
    """
    Exception raised when a required condition is not met.

    Custom exceptions can subclass this to provide more specific error handling.
    """


def require(
    condition: bool,
    *args,
    exception: Callable[..., Exception] = RequirementError,
    **kwargs,
):
    """
    Raise an exception if the given condition is False.

    Parameters:
        condition (bool): The condition to check.
        *args: Positional arguments passed to the exception constructor.
        exception (Callable[..., Exception]): Exception class to raise if the condition is False.
            Defaults to RequirementError.
        **kwargs: Keyword arguments passed to the exception constructor.

    Raises:
        exception: If `condition` is False, the specified exception is raised
                   with the provided arguments.

    Example:
        require(x > 0, "x must be positive")
        require(valid_config, exception=ConfigurationError)
    """
    if not condition:
        raise exception(*args, **kwargs)
