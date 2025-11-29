class BMW:
    def car_model(self):
        print("BMW X5")
    def car_price(self):
        print("Price: $65,000")
    def car_speed(self):
        print("Top Speed: 250 km/h")
class Ferrari:
    def car_model(self):
        print("Ferrari F8 Tributo")
    def car_price(self):
        print("Price: $280,000")
    def car_speed(self):
        print("Top Speed: 340 km/h")
def car_details(car):
    car.car_model()
    car.car_price()
    car.car_speed()
bmw_car = BMW()
ferrari_car = Ferrari()
car_details(bmw_car)
car_details(ferrari_car)
