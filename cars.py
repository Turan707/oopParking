from drivers import Driver
class Car:
    def __init__(
        self,
        brand, 
        model, 
        plate_number, 
        driver: Driver
    ):
        self.brand = brand
        self.model = model
        self.plate_number = plate_number
        self.driver = driver
        
    def show_info(self):
        print(f'Brand - {self.brand}\nModel - {self.model}\nPlate number - {self.plate_number}')
        
        
        