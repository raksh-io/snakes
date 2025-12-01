from turtle import Turtle
import time

STARTING_POSITION = [(0, 0), (-20, 0), (-40, 0)]
MOVE_DIST = 20
UP = 90
DOWN = 270
LEFT = 180
RIGHT = 0

BODY_COLORS = ["#00FFFF", "#33FFFF", "#66FFFF", "#99FFFF", "#CCFFFF", "#FFFFFF"]

class Snake:
    def __init__(self):
        self.segments = []
        self.create_snake()
        self.head = self.segments[0]

    def create_snake(self):
        for index, position in enumerate(STARTING_POSITION):
            color = BODY_COLORS[index % len(BODY_COLORS)]
            self.add_segment(position, color=color)

    def add_segment(self, position, color="white"):
        new_segment = Turtle("circle")
        new_segment.penup()
        new_segment.color(color)
        new_segment.speed("fastest")
        new_segment.goto(position)
        new_segment.shapesize(stretch_wid=1, stretch_len=1)
        self.segments.append(new_segment)

    def reset(self):
        self.fade_out()
        for seg in self.segments:
            seg.goto(1000, 1000)
        self.segments.clear()
        self.create_snake()
        self.head = self.segments[0]

    def extend(self):
        color = BODY_COLORS[len(self.segments) % len(BODY_COLORS)]
        self.add_segment(self.segments[-1].position(), color=color)

    def move(self):
        for seg_num in range(len(self.segments) - 1, 0, -1):
            x = self.segments[seg_num - 1].xcor()
            y = self.segments[seg_num - 1].ycor()
            self.segments[seg_num].goto(x, y)
        self.head.forward(MOVE_DIST)

    def up(self):
        if self.head.heading() != DOWN:
            self.head.setheading(UP)

    def down(self):
        if self.head.heading() != UP:
            self.head.setheading(DOWN)

    def left(self):
        if self.head.heading() != RIGHT:
            self.head.setheading(LEFT)

    def right(self):
        if self.head.heading() != LEFT:
            self.head.setheading(RIGHT)

    def pulse_body(self):
        """Pulse animation along the body."""
        for i, seg in enumerate(self.segments):
            size = 1 + 0.05 * ((time.time() * 5 + i) % 2)
            seg.shapesize(stretch_wid=size, stretch_len=size)

    def fade_out(self):
        """Smooth shrink effect on death."""
        for size in range(10, 0, -1):
            scale = size / 10
            for seg in self.segments:
                seg.shapesize(stretch_wid=scale, stretch_len=scale)
            time.sleep(0.02)
