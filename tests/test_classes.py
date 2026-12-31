"""Tests for the scripts in classes."""

import pytest

from classes.car import Battery, Car, ElectricCar
from classes.die import Die
from classes.restaurant import IceCreamStand


def test_odometer_can_go_up():
    car = Car("audi", "a4", 2016)
    car.update_odometer(100)
    car.increment_odometer(50)
    assert car.odometer_reading == 150


def test_odometer_cannot_be_rolled_back():
    car = Car("audi", "a4", 2016)
    car.update_odometer(100)
    with pytest.raises(ValueError, match="roll back"):
        car.update_odometer(99)
    with pytest.raises(ValueError, match="roll back"):
        car.increment_odometer(-1)
    assert car.odometer_reading == 100


def test_electric_car_is_a_car_with_a_battery():
    car = ElectricCar("tesla", "model s", 2016, battery_size_kwh=85)
    assert isinstance(car, Car)
    assert car.get_descriptive_name() == "2016 Tesla Model S"
    assert car.battery.get_range() == 270


def test_unknown_battery_size_has_no_range():
    assert Battery(60).get_range() is None


def test_die_rolls_stay_in_range():
    die = Die(6)
    assert all(1 <= die.roll() <= 6 for _ in range(200))


def test_ice_cream_stand_ignores_duplicate_flavors():
    stand = IceCreamStand("ahenfie", ["banana"])
    stand.add_flavor("apple")
    stand.add_flavor("banana")
    assert stand.flavors == ["banana", "apple"]
