import random
from turtle import Turtle

COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10


class CarManager:
    def __init__(self):
        self.cars = []

    def generate_car(self):
        options = (True, False)
        if random.randint(0, 6) == 6:
            new_car = self.Car()
            self.cars.append(new_car)

    def drive_cars(self, game_level):
        for car in self.cars:
            car_speed = STARTING_MOVE_DISTANCE + (MOVE_INCREMENT * (game_level - 1))
            car.drive(car_speed)

    class Car(Turtle):
        def __init__(self):
            super().__init__()
            self.color(random.choice(COLORS))
            self.penup()
            self.shape("square")
            self.shapesize(stretch_wid=1, stretch_len=2)
            self.setheading(180)
            self.goto(300, random.randint(-250, 250))

        def drive(self, car_speed):
            self.forward(car_speed)