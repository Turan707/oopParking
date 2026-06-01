from parking_line import ParkingLine
class Parking:
    def __init__(
        self
    ):
        self.lines = [ParkingLine(1), ParkingLine(2)]
        self.total_income = 0
        
       
    def park_car(self, car):
        for line in self.lines:
            spot = line.find_free_spot()
            
            if spot:
                spot.park_car(car)
                return
            
    def remove_car(self, plate_number, car):
        for line in self.lines:
            for spot in line.spots:
                if spot.car and spot.car.plate_number == plate_number:
                    cost = spot.calculate_price(car)
                    self.total_income += cost
                
                    print(f'Price$ - {cost}')
                
                    spot.remove_car()
                    return
        return 'There is no car'
    
    def show_free_spots(self):
        for line in self.lines:
            for spot in line.spots:
                if spot.is_free:
                    print(f'Spot {spot.spot_id} is free')
                    
    
        