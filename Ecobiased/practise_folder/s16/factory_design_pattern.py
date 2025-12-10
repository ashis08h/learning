from abc import ABC


class Car(ABC):

    def __init__(self, brand, model):
        self.brand = brand
        self.model = model


class Suv(Car):

    def __init__(self, brand, model):
        super().__init__(brand, model)
        self.car_type = "SUV"


class Truck(Car):

    def __init__(self, brand, model):
        super().__init__(brand, model)
        self.car_type = "Truck"


class Sedan(Car):
    