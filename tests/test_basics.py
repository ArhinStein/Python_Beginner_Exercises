"""Tests for the scripts in basics."""

import pytest

from basics.conditionals import (
    can_vote,
    get_admission_price,
    get_ordinal,
    is_username_taken,
)
from basics.number_checks import is_even, is_multiple_of
from basics.rental_car import is_available
from basics.restaurant_seating import needs_to_wait


@pytest.mark.parametrize(
    ("age", "price"),
    [(3, 0), (4, 5), (17, 5), (18, 20), (64, 20), (65, 10)],
)
def test_admission_price_changes_at_each_age_limit(age, price):
    assert get_admission_price(age) == price


@pytest.mark.parametrize(
    ("number", "expected"),
    [
        (1, "1st"),
        (2, "2nd"),
        (3, "3rd"),
        (4, "4th"),
        (11, "11th"),
        (12, "12th"),
        (21, "21st"),
        (112, "112th"),
    ],
)
def test_get_ordinal(number, expected):
    assert get_ordinal(number) == expected


def test_can_vote_from_age_18():
    assert not can_vote(17)
    assert can_vote(18)


def test_username_check_ignores_case():
    assert is_username_taken("JOHN", ["john", "emma"])
    assert not is_username_taken("sam", ["john", "emma"])


def test_number_checks():
    assert is_even(4)
    assert not is_even(7)
    assert is_multiple_of(30, 10)
    assert not is_multiple_of(35, 10)


def test_only_groups_over_eight_wait():
    assert not needs_to_wait(8)
    assert needs_to_wait(9)


def test_rental_car_ignores_case_and_spaces():
    assert is_available(" Subaru ")
    assert not is_available("bmw")
