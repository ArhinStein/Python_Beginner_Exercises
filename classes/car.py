"""Model cars and electric cars with inheritance and composition."""


class Car:
    """A simple model of a car."""

    def __init__(self, make, model, year):
        """Store the car's details and start the odometer at zero."""
        self.make = make
        self.model = model
        self.year = year
        self.odometer_reading = 0

    def get_descriptive_name(self):
        """Return the year, make and model as one name."""
        return f"{self.year} {self.make} {self.model}".title()

    def update_odometer(self, mileage):
        """Set the odometer reading.

        Raises ValueError if this would roll the odometer back.
        """
        if mileage < self.odometer_reading:
            raise ValueError("You can't roll back an odometer.")
        self.odometer_reading = mileage

    def increment_odometer(self, miles):
        """Add miles to the odometer reading.

        Raises ValueError if miles is negative.
        """
        if miles < 0:
            raise ValueError("You can't roll back an odometer.")
        self.odometer_reading += miles


class Battery:
    """A simple model of an electric car's battery."""

    # Example range in miles for each battery size in kWh.
    RANGES = {70: 240, 85: 270}

    def __init__(self, size_kwh=70):
        """Store the battery size in kWh."""
        self.size_kwh = size_kwh

    def get_range(self):
        """Return the range in miles, or None if it isn't known."""
        return self.RANGES.get(self.size_kwh)


class ElectricCar(Car):
    """A car that runs on a battery."""

    def __init__(self, make, model, year, battery_size_kwh=70):
        """Set up the car, then add its battery."""
        super().__init__(make, model, year)
        self.battery = Battery(battery_size_kwh)
