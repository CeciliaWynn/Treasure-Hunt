import random
mode = input("Treasure Hunt: Enter Your Level Choice: Easy or Hard ")
print('''You sense a treasure nearby, but will you reach it in time?
    Move one unit at a time with an option to dig up blocks dirt to climb on later. 
    In the hard version, you have a limited inventory and carrying blocks tires you out.
    Try to find the treasure in as few turns as possible!
Turn:
    Move: Type W, A, S, D, or Give Up
    Action:Type Dig, Climb, or Rest''')
start = input("Type Ready to Begin! ")

# Environment
# x_env = (0,7)
# y_env = (0,7)
# z_env = (0,8)

# env = (x_env, y_env, z_env)

# Starting Position
x = 0
y = 0
z = 4

# Tracking Position
position = (x,y,z)

# Generate Treasure
random_position=tuple(random.randint(0,7) for _ in range(3))
print(f"The mysterious aura seems to be radiating from this location:{random_position}")

# Game Difficulty
if mode == "Easy":
    i = 20

    if start == "Ready":
        print(f"Your position is ({x},{y},{z})." )

    while position != (random_position):
        c = input("What is your move? ")
        print(c)
        if c == "W":
            y = y + 1
        elif c == "A":
            x = x - 1
        elif c == "S":
            y = y - 1
        elif c == "D":
            x = x + 1
        elif c == "Give Up":
            break
        else:
            print("Try Again")
        i = i - 1
        print(f"{i} moves left! Your position is ({x},{y},{z}).")
        d = input("what is your action? ")
        print(d)
        if d == "Dig":
            z = z - 1
        elif d == "Climb":
            z = z + 1
        elif d == "Rest":
            print("Not there yet!")
        else:
            print("Try Again")

elif mode == "Hard":
    i = 10
    j = 3
    if start == "Ready":
        print(f"Your position is ({x},{y},{z})." )

    while position != (random_position) and i > 0:
        c = input("What is your move? ")
        print(c)
        if c == "W":
            y = y + 1
        elif c == "A":
            x = x - 1
        elif c == "S":
            y = y - 1
        elif c == "D":
            x = x + 1
        elif c == "Give Up":
            break
        else:
            print("Try Again")
        i = i - 1
        print(f"{i} moves left! Your position is ({x},{y},{z}).")
        d = input("what is your action? ")
        print(d)
        if d == "Dig":
            z = z - 1
            j = j - 1
            i = 0 + j
            print(f"{j} more inventory slots. {i} more moves until you tire.")
        elif d == "Climb":
            z = z + 1
            j = j + 1
            i = 0 + j
            print(f"{j} more inventory slots. {i} more moves until you tire.")
        elif d == "Rest":
            print("Not there yet!")
        else:
            print("Try Again")
else:
    print("Try Again")
if position == (random_position):
    print("You Win!")
else:
    print("Game over")



# User selects game mode
# User learns rules
# User makes move until they win, losing if they exceed a set number of turns
# User digging accumulates fatigue and takes up inventory
# User can die of fatigue