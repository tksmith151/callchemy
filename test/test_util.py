import pytest

from callguard import MISSING, coalesce, select


def test_select_returns_first_valid():
    assert select(MISSING, 0, 1) == 0
    assert select(MISSING, MISSING, "value") == "value"
    assert select(42) == 42


def test_select_with_custom_check():
    assert select(None, "", "data", check=bool) == "data"
    assert select(0, -1, check=lambda x: x < 0) == -1


def test_select_raises_on_no_match():
    with pytest.raises(ValueError):
        select(MISSING, MISSING)
    with pytest.raises(ValueError):
        select(None, "", 0, check=bool)


def test_coalesce_returns_first_valid():
    assert coalesce(lambda: MISSING, lambda: 10) == 10
    assert coalesce(lambda: MISSING, lambda: MISSING, lambda: "x") == "x"


def test_coalesce_with_custom_check():
    assert coalesce(lambda: "", lambda: "ok", check=bool) == "ok"
    assert coalesce(lambda: 0, lambda: -1, check=lambda x: x < 0) == -1


def test_coalesce_raises_on_no_match():
    with pytest.raises(ValueError):
        coalesce(lambda: MISSING, lambda: MISSING)
    with pytest.raises(ValueError):
        coalesce(lambda: None, lambda: "", check=bool)


def test_coalesce_is_lazy():
    called = []

    def good():
        called.append("good")
        return "ok"

    def bad():
        called.append("bad")
        raise AssertionError("This thunk should not be called")

    assert coalesce(lambda: MISSING, good, bad) == "ok"
    assert called == ["good"]
