from car import ElectricCar

my_tesla = ElectricCar('tesla', 'model s', 2016)
print(my_tesla.get_descriptive_name())
my_tesla.read_odometer()
my_tesla.update_odometer(4500)
my_tesla.increment_odometer(49505)
