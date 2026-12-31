"""Tests for the scripts in loops."""

import pytest

from loops.movie_tickets import get_ticket_price
from loops.sandwich_orders import make_sandwiches
from loops.while_loops import verify_users


@pytest.mark.parametrize(
    ("age", "price"), [(2, 0), (3, 10), (12, 10), (13, 15)]
)
def test_ticket_price_changes_at_each_age_limit(age, price):
    assert get_ticket_price(age) == price


def test_sold_out_sandwiches_are_skipped():
    orders = ["pastrami", "tuna", "pastrami", "cheese"]
    assert make_sandwiches(orders, sold_out=("pastrami",)) == [
        "tuna",
        "cheese",
    ]


def test_verify_users_does_not_change_the_original_list():
    users = ["alice", "brian"]
    assert verify_users(users) == ["brian", "alice"]
    assert users == ["alice", "brian"]
