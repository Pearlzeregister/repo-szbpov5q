"""Tests for the validators module."""

import pytest
from src.validators import (
    is_valid_email,
    is_valid_url,
    is_valid_ip,
    is_valid_phone,
    is_strong_password,
    is_valid_date,
    is_valid_credit_card,
    is_valid_hex_color,
)


class TestIsValidEmail:
    def test_valid_emails(self):
        assert is_valid_email("user@example.com") is True
        assert is_valid_email("first.last@domain.org") is True
        assert is_valid_email("user+tag@sub.domain.co") is True

    def test_invalid_emails(self):
        assert is_valid_email("") is False
        assert is_valid_email("no-at-sign") is False
        assert is_valid_email("@no-local.com") is False
        assert is_valid_email("user@.com") is False
        assert is_valid_email("user@domain") is False


class TestIsValidUrl:
    def test_valid_urls(self):
        assert is_valid_url("http://example.com") is True
        assert is_valid_url("https://www.example.org/path") is True
        assert is_valid_url("https://sub.domain.co/a/b") is True

    def test_invalid_urls(self):
        assert is_valid_url("") is False
        assert is_valid_url("ftp://example.com") is False
        assert is_valid_url("example.com") is False
        assert is_valid_url("http://") is False


class TestIsValidIp:
    def test_valid_ips(self):
        assert is_valid_ip("192.168.1.1") is True
        assert is_valid_ip("0.0.0.0") is True
        assert is_valid_ip("255.255.255.255") is True

    def test_invalid_ips(self):
        assert is_valid_ip("") is False
        assert is_valid_ip("256.1.1.1") is False
        assert is_valid_ip("1.2.3") is False
        assert is_valid_ip("1.2.3.4.5") is False
        assert is_valid_ip("abc.def.ghi.jkl") is False
        assert is_valid_ip("01.02.03.04") is False


class TestIsValidPhone:
    def test_valid_phones(self):
        assert is_valid_phone("2125551234") is True
        assert is_valid_phone("+12125551234") is True
        assert is_valid_phone("(212) 555-1234") is True
        assert is_valid_phone("212-555-1234") is True

    def test_invalid_phones(self):
        assert is_valid_phone("") is False
        assert is_valid_phone("123") is False
        assert is_valid_phone("1234567890") is False


class TestIsStrongPassword:
    def test_strong_passwords(self):
        assert is_strong_password("Str0ng!Pass") is True
        assert is_strong_password("C0mpl3x@pw") is True

    def test_weak_passwords(self):
        assert is_strong_password("short") is False
        assert is_strong_password("alllowercase1!") is False
        assert is_strong_password("ALLUPPERCASE1!") is False
        assert is_strong_password("NoDigits!here") is False
        assert is_strong_password("NoSpecial1char") is False


class TestIsValidDate:
    def test_valid_dates(self):
        assert is_valid_date("2024-01-15") is True
        assert is_valid_date("2000-12-31") is True

    def test_invalid_dates(self):
        assert is_valid_date("not-a-date") is False
        assert is_valid_date("2024-13-01") is False
        assert is_valid_date("2024-02-30") is False

    def test_custom_format(self):
        assert is_valid_date("15/01/2024", "%d/%m/%Y") is True
        assert is_valid_date("2024-01-15", "%d/%m/%Y") is False


class TestIsValidCreditCard:
    def test_valid_card_numbers(self):
        assert is_valid_credit_card("4532015112830366") is True
        assert is_valid_credit_card("4532-0151-1283-0366") is True

    def test_invalid_card_numbers(self):
        assert is_valid_credit_card("1234567890123456") is False
        assert is_valid_credit_card("123") is False
        assert is_valid_credit_card("12345678901234567890") is False


class TestIsValidHexColor:
    def test_valid_hex_colors(self):
        assert is_valid_hex_color("#fff") is True
        assert is_valid_hex_color("#FFF") is True
        assert is_valid_hex_color("#ff00aa") is True
        assert is_valid_hex_color("#000000") is True

    def test_invalid_hex_colors(self):
        assert is_valid_hex_color("") is False
        assert is_valid_hex_color("#gg0000") is False
        assert is_valid_hex_color("ff0000") is False
        assert is_valid_hex_color("#ffff") is False
