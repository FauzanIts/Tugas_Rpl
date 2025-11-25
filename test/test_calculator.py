import pytest
from calculator import add, average


def test_add_positive_numbers():
    assert add(2, 3) == 5


def test_add_negative_numbers():
    assert add(-1, -2) == -3


def test_average_normal_list():
    assert average([2, 4, 6]) == 4


def test_average_raises_on_empty_list():
    with pytest.raises(ValueError):
        average([])
