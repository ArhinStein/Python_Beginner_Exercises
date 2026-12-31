"""Tests for the scripts in functions."""

from functions.albums import make_album
from functions.cities import describe_city
from functions.name_formatter import get_formatted_name


def test_formatted_name_with_and_without_a_middle_name():
    assert get_formatted_name("ada", "lovelace") == "Ada Lovelace"
    assert get_formatted_name("ada", "lovelace", "king") == "Ada King Lovelace"


def test_track_count_is_optional():
    assert "track_count" not in make_album("kojo antwi", "daddy anoma")
    album = make_album("kojo antwi", "daddy anoma", track_count=12)
    assert album["track_count"] == 12


def test_describe_city_uses_the_default_country():
    assert describe_city("accra") == "Accra is in Ghana."
    assert describe_city("dakar", "senegal") == "Dakar is in Senegal."
