import pytest

from callguard.require import RequirementError, require


def test_require_passes_when_condition_is_true():
    # Should do nothing when condition is True
    require(True, "Should not raise")


def test_require_raises_default_exception():
    with pytest.raises(RequirementError):
        require(False)


def test_require_raises_default_exception_with_custom_message():
    with pytest.raises(RequirementError) as exc_info:
        require(False, "Custom failure message")
    assert str(exc_info.value) == "Custom failure message"


def test_require_raises_custom_exception_class():
    class CustomError(Exception):
        pass

    with pytest.raises(CustomError) as exc_info:
        require(False, "custom error", exception=CustomError)
    assert str(exc_info.value) == "custom error"


def test_require_passes_kwargs_to_exception_constructor():
    class CustomError(Exception):
        def __init__(self, message, code=None):
            super().__init__(f"{message} (code: {code})")
            self.code = code

    with pytest.raises(CustomError) as exc_info:
        require(False, "Something went wrong", code=404, exception=CustomError)
    assert str(exc_info.value) == "Something went wrong (code: 404)"
    assert exc_info.value.code == 404
