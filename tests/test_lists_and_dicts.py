"""Tests for the scripts in lists_and_dicts."""

import pytest

from lists_and_dicts.date_formatter import format_date
from lists_and_dicts.domain_extractor import get_domain
from lists_and_dicts.favorite_languages import count_votes
from lists_and_dicts.heights import get_tallest


@pytest.mark.parametrize(
    ("day", "expected"),
    [
        (1, "May 1st, 2020"),
        (12, "May 12th, 2020"),
        (22, "May 22nd, 2020"),
        (31, "May 31st, 2020"),
    ],
)
def test_format_date(day, expected):
    assert format_date(2020, 5, day) == expected


@pytest.mark.parametrize(("month", "day"), [(0, 1), (13, 1), (5, 0), (5, 32)])
def test_format_date_rejects_values_out_of_range(month, day):
    with pytest.raises(ValueError, match="must be between"):
        format_date(2020, month, day)


@pytest.mark.parametrize(
    ("url", "domain"),
    [
        ("http://www.example.com", "example.com"),
        ("https://docs.python.org/3/", "docs.python.org"),
        ("not a url", ""),
    ],
)
def test_get_domain(url, domain):
    assert get_domain(url) == domain


def test_count_votes():
    votes = count_votes({"jen": "Python", "sarah": "C", "phil": "Python"})
    assert votes == {"Python": 2, "C": 1}


def test_get_tallest():
    people = [{"name": "a", "height_cm": 160}, {"name": "b", "height_cm": 170}]
    assert get_tallest(people)["name"] == "b"
