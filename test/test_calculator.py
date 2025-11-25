import sys
from pathlib import Path

# Tambah root project ke sys.path biar bisa import calculator.py
ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR))

import pytest  # setelah sys.path di-set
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
