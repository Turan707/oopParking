class ParkingLine:
    
    MAX_SPOTS_LIMIT = 10
    
    def __init__(
        self,
        line_number
    ):
        self.line_number = line_number
        self.spots = []
        
        self.create_spot()
        
    def create_spot(self):
        from parking_spot import ParkingSpot
        for i in range(self.MAX_SPOTS_LIMIT):
            spot = ParkingSpot(i, price_per_hour=10)
            self.spots.append(spot)
        
    def find_free_spot(self):
        for spot in self.spots:
            if spot.is_free:
                return spot
        
    
    def show_line_info(self):
        print(f'Line number - {self.line_number}\nSpots - {self.spots}')
        