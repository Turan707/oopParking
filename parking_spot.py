from datetime import datetime
class ParkingSpot:
    def __init__(
        self,
        spot_id,
        price_per_hour
    ):
        self.spot_id = spot_id
        self.is_free = True
        self.car = None
        self.start_time = None
        self.price_per_hour = price_per_hour
        
    def park_car(self, car):
        self.car = car
        self.is_free = False
        self.start_time = datetime.now()
        print(f'Car parked in {self.spot_id} spot')
        
    def remove_car(self):
        parking_time = datetime.now() - self.start_time
        print(f'Parking time: {parking_time}')
        self.car = None
        self.is_free = True
        print('Car drove away!')
        
    def calculate_price(self, car):
        time_spent = datetime.now() - self.start_time
        total_cost = round(time_spent.total_seconds()/3600 * self.price_per_hour, 2)
        if car.driver.balance >= total_cost:
            car.driver.balance -= total_cost
        else:
            print('Not enough balance!')
        print(f'Total cost: {total_cost}$')
        print(f'Driver balance left: {car.driver.balance}')
        return total_cost
        
    def show_status(self):
        print('The spot is free' if self.is_free else 'The spot is not free')       