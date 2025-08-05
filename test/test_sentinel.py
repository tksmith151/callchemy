import pytest

from callguard import (  # Replace 'your_module' with the actual module name
    MISSING,
    Sentinel,
)


def test_singleton_behavior():
    a = Sentinel("UNIQUE")
    b = Sentinel("UNIQUE")
    c = Sentinel("DIFFERENT")
    assert a is b, "Sentinel should return the same instance for the same name"
    assert a is not c, "Different names should result in different instances"


def test_repr():
    name = "EXAMPLE"
    s = Sentinel(name)
    assert repr(s) == name, "String representation should be formatted same as name"
    assert s is Sentinel(repr(s)), "String representation can be used to get instance"


def test_truthy_and_falsy_behavior():
    falsy = Sentinel("FALSE")
    truthy = Sentinel("TRUE", truthy=True)

    assert not falsy, "Falsy sentinel should evaluate to False"
    assert truthy, "Truthy sentinel should evaluate to True"


def test_call_returns_self():
    s = Sentinel("CALLABLE")
    assert s() is s, "Calling a sentinel should return itself"


def test_immutable_after_init():
    s = Sentinel("IMMUTABLE")
    with pytest.raises(AttributeError, match="Can't modify attribute"):
        s._name = "CHANGED"


def test_can_modify_before_freeze():
    class CustomSentinel(Sentinel):
        pass

    cs = CustomSentinel("TEMP")
    object.__setattr__(cs, "_frozen", False)
    cs._name = "CHANGED"
    cs._truthy = True
    object.__setattr__(cs, "_frozen", True)
    assert repr(cs) == "CHANGED"
    assert bool(cs) is True


def test_missing_instance_behavior():
    assert isinstance(MISSING, Sentinel), "MISSING should be a Sentinel instance"
    assert not MISSING, "MISSING should evaluate as False"
    assert repr(MISSING) == "MISSING", "MISSING should have correct representation"
    assert MISSING() is MISSING, "MISSING should return itself when called"
    with pytest.raises(AttributeError):
        MISSING._name = "oops"
