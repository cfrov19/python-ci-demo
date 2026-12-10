import pytest

from calc import grade


def test_grades():
    assert grade(95) == "A"
    assert grade(85) == "B"
    assert grade(40) == "F"


def test_boundary():
    assert grade(91) == "A"
    assert grade(90) == "B"


def test_invalid_score():
    with pytest.raises(ValueError):
        grade(120)
