from turtle import Turtle
import random
import time

class Food(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.penup()
        self.shapesize(stretch_len=0.5, stretch_wid=0.5)
        self.color("red")
        self.speed("fastest")
        self.refresh()
        self.breathing_up = True

    def refresh(self):
        random_x = random.randint(-280, 280)
        random_y = random.randint(-280, 280)
        self.goto(random_x, random_y)
        self.shapesize(stretch_len=0.5, stretch_wid=0.5)

    def breathing_animation(self):
        """Food pulse (scale up and down)."""
        size = self.shapesize()[0]
        if self.breathing_up:
            size += 0.02
            if size >= 0.8:
                self.breathing_up = False
        else:
            size -= 0.02
            if size <= 0.5:
                self.breathing_up = True
        self.shapesize(stretch_len=size, stretch_wid=size)

    def flash_food(self, duration=0.1):
        """Flash the food briefly when eaten."""
        self.hideturtle()
        time.sleep(duration)
        self.showturtle()
