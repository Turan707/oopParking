class Driver:
    def __init__(
        self,
        name, 
        license_id, 
        phone,
        balance
    ):
        self.name = name
        self.license_id = license_id
        self.phone = phone
        self.balance = balance
        
    def show_info(self):
        print(f'Driver - {self.name}\nLicense id - {self.license_id}\nPhone number - {self.phone}\nBalance - {self.balance}')
        
        