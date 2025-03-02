import pytest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))
from functional import calculate

def test_addition():
    assert calculate(2, 3, "сложение") == 5

def test_subtraction():
    assert calculate(10, 4, "вычитание") == 6

def test_multiplication():
    assert calculate(3, 5, "умножение") == 15

def test_division():
    assert calculate(8, 2, "деление") == 4

def test_division_by_zero():
    with pytest.raises(ValueError, match="Деление на ноль невозможно"):
        calculate(5, 0, "деление")

def test_invalid_operation():
    with pytest.raises(ValueError, match="Неизвестная операция"):
        calculate(5, 5, "неверная операция")
