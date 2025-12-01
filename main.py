from turtle import Screen
from scoreboard import Scoreboard
from snake import Snake
from food import Food
import time

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Snake Game")
screen.tracer(0)

snake = Snake()
food = Food()
scoreboard = Scoreboard()

screen.listen()
screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(snake.left, "Left")
screen.onkey(snake.right, "Right")

def flash_screen(duration=0.15):
    """Flash the screen red briefly."""
    screen.bgcolor("red")
    screen.update()
    time.sleep(duration)
    screen.bgcolor("black")
    screen.update()

game_is_on = True
while game_is_on:
    screen.update()
    time.sleep(0.08)

    # Move snake and animate
    snake.move()
    snake.pulse_body()

    # Animate food breathing
    food.breathing_animation()

    # Detect collision with food
    if snake.head.distance(food) < 15:
        food.flash_food(duration=0.1)
        food.refresh()
        snake.extend()
        scoreboard.increase_score()

    # Detect collision with wall
    if (snake.head.xcor() > 290 or snake.head.xcor() < -290
            or snake.head.ycor() > 290 or snake.head.ycor() < -290):
        flash_screen()
        snake.fade_out()
        scoreboard.reset()
        snake.reset()

    # Detect collision with tail
    for segment in snake.segments[1:]:
        if snake.head.distance(segment) < 10:
            flash_screen()
            snake.fade_out()
            scoreboard.reset()
            snake.reset()

screen.exitonclick()
