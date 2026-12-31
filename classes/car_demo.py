"""Practice importing classes and using their attributes and methods."""

from classes.car import Car, ElectricCar


def main():
    """Create a car and an electric car, then print their details."""
    beetle = Car("volkswagen", "beetle", 2016)
    beetle.update_odometer(4500)
    beetle.increment_odometer(500)
    print(beetle.get_descriptive_name())
    print(f"Odometer: {beetle.odometer_reading} miles")

    tesla = ElectricCar("tesla", "model s", 2016)
    print(f"\n{tesla.get_descriptive_name()}")
    print(f"Battery: {tesla.battery.size_kwh} kWh")
    print(f"Range: about {tesla.battery.get_range()} miles")


if __name__ == "__main__":
    main()
