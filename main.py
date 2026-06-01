import time
from drivers import Driver
from cars import Car
from parking_spot import ParkingSpot
from parking_line import ParkingLine
from parking import Parking


driver_1 = Driver('Anton', '123-123', '0505212345', 500)
car_1 = Car('Mercedes', 'A-180', '22-ZZ-22', driver_1)

parking = Parking()

parking.park_car(car_1)

time.sleep(3)

parking.remove_car('22-ZZ-22', car_1)



parking.show_free_spots()