# Christopher Monarrez M15P2


# Variables

# Car Class
class car:
    def __init__(self, make, model, sticker_price):
        self.make = make
        self.model = model
        self.sticker_price = sticker_price

    def discount_price(self):
        return self.sticker_price * .90


# Sports Car Class
class sportcar(car):
    def __init__(self, make, model, sticker_price, wheels, engine, interior):
        super().__init__(make, model, sticker_price)
        self.wheels = wheels
        self.engine = engine
        self.interior = interior

    def sportWheels(self):
        if self.wheels == "Y":
            return 1000
        return 0

    def sportEngine(self):
        if self.engine == "Y":
            return 3000
        return 0

    def sportInterior(self):
        if self.interior == "Y":
            return 2000
        return 0

    def updated_price(self):
        price = self.discount_price()
        price = price + self.sportWheels()
        price = price + self.sportEngine()
        price = price + self.sportInterior()
        return price


# Calculations

# Making Car Examples
car_1 = car("Toyota", "Camry", 30000)
car_2 = car("Honda", "Accord", 35000)

# Making Sports Cars
sportcar_1 = sportcar("Ford", "Mustang", 45000, "Y", "Y", "Y")
sportcar_2 = sportcar("Chevrolet", "Camaro", 40000, "Y", "N", "N")


# Display

# Car 1
print("Car 1")
print("Make: ", car_1.make)
print("Model: ", car_1.model)
print("Sticker Price: ", car_1.sticker_price)
print("Discount Price: ", car_1.discount_price())
print()

# Car 2
print("Car 2")
print("Make: ", car_2.make)
print("Model: ", car_2.model)
print("Sticker Price: ", car_2.sticker_price)
print("Discount Price: ", car_2.discount_price())
print()

# Sports Car 1
print("Sportcar 1")
print("Make: ", sportcar_1.make)
print("Model: ", sportcar_1.model)
print("Sticker Price: ", sportcar_1.sticker_price)
print("Updated Price: ", sportcar_1.updated_price())
print()

# Sports Car 2
print("Sportcar 2")
print("Make: ", sportcar_2.make)
print("Model: ", sportcar_2.model)
print("Sticker Price: ", sportcar_2.sticker_price)
print("Updated Price: ", sportcar_2.updated_price())
