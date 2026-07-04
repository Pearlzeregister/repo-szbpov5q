"""Tests for the converters module."""

import pytest
from src.converters import (
    celsius_to_fahrenheit,
    fahrenheit_to_celsius,
    km_to_miles,
    miles_to_km,
    kg_to_pounds,
    pounds_to_kg,
    liters_to_gallons,
    gallons_to_liters,
    decimal_to_binary,
    binary_to_decimal,
    decimal_to_hex,
    hex_to_decimal,
    rgb_to_hex,
    hex_to_rgb,
)


class TestTemperature:
    def test_celsius_to_fahrenheit(self):
        assert celsius_to_fahrenheit(0) == 32
        assert celsius_to_fahrenheit(100) == 212
        assert celsius_to_fahrenheit(-40) == -40

    def test_fahrenheit_to_celsius(self):
        assert fahrenheit_to_celsius(32) == 0
        assert fahrenheit_to_celsius(212) == 100
        assert fahrenheit_to_celsius(-40) == -40


class TestDistance:
    def test_km_to_miles(self):
        assert round(km_to_miles(1), 4) == 0.6214
        assert km_to_miles(0) == 0

    def test_miles_to_km(self):
        assert round(miles_to_km(1), 4) == 1.6093
        assert miles_to_km(0) == 0


class TestWeight:
    def test_kg_to_pounds(self):
        assert round(kg_to_pounds(1), 4) == 2.2046
        assert kg_to_pounds(0) == 0

    def test_pounds_to_kg(self):
        assert round(pounds_to_kg(1), 4) == 0.4536
        assert pounds_to_kg(0) == 0


class TestVolume:
    def test_liters_to_gallons(self):
        assert round(liters_to_gallons(1), 4) == 0.2642
        assert liters_to_gallons(0) == 0

    def test_gallons_to_liters(self):
        assert round(gallons_to_liters(1), 4) == 3.7854
        assert gallons_to_liters(0) == 0


class TestNumberBase:
    def test_decimal_to_binary(self):
        assert decimal_to_binary(0) == "0"
        assert decimal_to_binary(10) == "1010"
        assert decimal_to_binary(255) == "11111111"

    def test_decimal_to_binary_invalid(self):
        with pytest.raises(ValueError):
            decimal_to_binary(-1)
        with pytest.raises(ValueError):
            decimal_to_binary(1.5)

    def test_binary_to_decimal(self):
        assert binary_to_decimal("0") == 0
        assert binary_to_decimal("1010") == 10
        assert binary_to_decimal("11111111") == 255

    def test_binary_to_decimal_invalid(self):
        with pytest.raises(ValueError):
            binary_to_decimal("abc")

    def test_decimal_to_hex(self):
        assert decimal_to_hex(0) == "0"
        assert decimal_to_hex(255) == "ff"
        assert decimal_to_hex(16) == "10"

    def test_decimal_to_hex_invalid(self):
        with pytest.raises(ValueError):
            decimal_to_hex(-1)

    def test_hex_to_decimal(self):
        assert hex_to_decimal("ff") == 255
        assert hex_to_decimal("10") == 16
        assert hex_to_decimal("0") == 0

    def test_hex_to_decimal_invalid(self):
        with pytest.raises(ValueError):
            hex_to_decimal("xyz")


class TestColor:
    def test_rgb_to_hex(self):
        assert rgb_to_hex(0, 0, 0) == "#000000"
        assert rgb_to_hex(255, 255, 255) == "#ffffff"
        assert rgb_to_hex(255, 0, 128) == "#ff0080"

    def test_rgb_to_hex_invalid(self):
        with pytest.raises(ValueError):
            rgb_to_hex(256, 0, 0)
        with pytest.raises(ValueError):
            rgb_to_hex(-1, 0, 0)

    def test_hex_to_rgb(self):
        assert hex_to_rgb("#000000") == (0, 0, 0)
        assert hex_to_rgb("#ffffff") == (255, 255, 255)
        assert hex_to_rgb("ff0080") == (255, 0, 128)

    def test_hex_to_rgb_invalid(self):
        with pytest.raises(ValueError):
            hex_to_rgb("#fff")
        with pytest.raises(ValueError):
            hex_to_rgb("#xyzxyz")
