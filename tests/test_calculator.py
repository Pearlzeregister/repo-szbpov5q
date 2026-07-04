"""Tests for the calculator module."""

import pytest
from src.calculator import (
    add,
    subtract,
    multiply,
    divide,
    power,
    modulo,
    factorial,
    gcd,
    lcm,
)


def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(0, 0) == 0


def test_subtract():
    assert subtract(5, 3) == 2
    assert subtract(0, 0) == 0
    assert subtract(3, 5) == -2


def test_multiply():
    assert multiply(3, 4) == 12
    assert multiply(0, 5) == 0
    assert multiply(-2, 3) == -6


def test_divide():
    assert divide(10, 2) == 5.0
    assert divide(7, 2) == 3.5


def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(1, 0)


def test_power():
    assert power(2, 3) == 8
    assert power(5, 0) == 1
    assert power(10, 1) == 10


def test_modulo():
    assert modulo(10, 3) == 1
    assert modulo(15, 5) == 0
    assert modulo(7, 2) == 1


def test_modulo_by_zero():
    with pytest.raises(ValueError):
        modulo(10, 0)


def test_factorial():
    assert factorial(0) == 1
    assert factorial(1) == 1
    assert factorial(5) == 120
    assert factorial(10) == 3628800


def test_factorial_invalid():
    with pytest.raises(ValueError):
        factorial(-1)
    with pytest.raises(ValueError):
        factorial(2.5)


def test_gcd():
    assert gcd(12, 8) == 4
    assert gcd(7, 13) == 1
    assert gcd(0, 5) == 5
    assert gcd(-12, 8) == 4


def test_lcm():
    assert lcm(4, 6) == 12
    assert lcm(3, 5) == 15
    assert lcm(0, 5) == 0
    assert lcm(7, 7) == 7
