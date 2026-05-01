import pandas
import turtle
import ast
IMAGE = "./indian_states_map.gif"

screen = turtle.Screen()
screen.setup(width=516, height=599)
screen.addshape(IMAGE)
screen.title("Indian State Quizz")
turtle.shape(IMAGE)


states_data = pandas.read_csv("./indian_states.csv")
correct_guess = []
states = states_data.states.to_list()

while len(correct_guess) < len(states_data):
    answer = screen.textinput(title=f"{len(correct_guess)}/{len(states_data)} States Correct", prompt="what's another state name?").title()
    if answer == "Exit":
        states_to_learn = []
        for state in states:
            if state not in correct_guess:
                states_to_learn.append(state)
        new_data = pandas.DataFrame(states_to_learn)
        new_data.to_csv("./indian_states_to_learn.csv")
        break
    if answer in states:
        correct_guess.append(answer)
        state_index = states_data[states_data.states == answer].index[0]
        cords = ast.literal_eval(states_data.coordinates[state_index])
        new_t = turtle.Turtle()
        new_t.hideturtle()
        new_t.penup()
        new_t.goto(cords)
        new_t.write(f"{answer}")
