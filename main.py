from turtle import Turtle, Screen
import random

is_run_on = False
screen = Screen()
screen.setup(500,400)
user_bet = screen.textinput(title="Make your bet", prompt="What color do you think is going to win?").lower()
colors = ['red', 'orange', 'yellow', 'green', 'blue', 'purple']
turtles = []

y=-70
for turtle_index in range(0,6):
    new_turtle = Turtle(shape='turtle')
    new_turtle.penup()
    new_turtle.color(colors[turtle_index])
    new_turtle.goto(x=-230,y=y)
    y+=30
    turtles.append(new_turtle)

is_run_on = True

while is_run_on:
    for turtle in turtles:
        if turtle.xcor() > 230:
            is_run_on = False
            if turtle.pencolor() == user_bet:
                print(f"You won! The {turtle.pencolor()} turtle has reached the final!")
            else:
                print(f"You lose! The {turtle.pencolor()} turtle has reached the final!")
        turtle.forward(random.randint(0,10))


screen.exitonclick()