# ------------------------------------------
#  ROBOT MOVEMENT CHALLENGE — SOLUTIONS
#  (Teacher copy)
# ------------------------------------------

# The robot's starting position
robot_x = 0
robot_y = 0

# How far the robot moves in one step
step = 1


# ---------- EXAMPLE (was already done) ----------
def move_up():
    global robot_y
    robot_y = robot_y + step
    print("Robot moved UP")


# ---------- TODO 1: SOLUTION ----------
def move_down():
    global robot_y
    robot_y = robot_y - step
    print("Robot moved DOWN")


# ---------- TODO 2: SOLUTION ----------
def move_right():
    global robot_x
    robot_x = robot_x + step
    print("Robot moved RIGHT")


# ---------- TODO 3: SOLUTION ----------
def move_left():
    global robot_x
    robot_x = robot_x - step
    print("Robot moved LEFT")


# ---------- Already provided ----------
def show_position():
    print("Robot is at position:", robot_x, ",", robot_y)


# ------------------------------------------
#  TESTS (expected output shown in comments)
# ------------------------------------------
show_position()      # Robot is at position: 0 , 0

move_up()
move_up()
move_right()
show_position()      # Robot is at position: 1 , 2

move_down()
move_left()
show_position()      # Robot is at position: 0 , 1


# ------------------------------------------
#  BONUS CHALLENGE SOLUTIONS
# ------------------------------------------

# Bonus 1: Changing 'step' to 2
# -> Every move now changes the position by 2 instead of 1.
#    Good discussion point: one variable controls ALL functions.

# Bonus 2: move by any amount using a parameter
def move_up_by(amount):
    global robot_y
    robot_y = robot_y + amount
    print("Robot moved UP by", amount)

# Common student mistake: writing move_up_by(step) inside and
# ignoring the parameter. Check they actually use 'amount'.

# Bonus 3: return to the starting position
def go_home():
    global robot_x, robot_y
    robot_x = 0
    robot_y = 0
    print("Robot returned home!")

# Quick test of the bonus functions:
move_up_by(5)
show_position()      # Robot is at position: 0 , 6
go_home()
show_position()      # Robot is at position: 0 , 0


# ------------------------------------------
#  TEACHER NOTES
# ------------------------------------------
# Common mistakes to watch for:
# 1. Forgetting the 'global' line -> Python creates a new local
#    variable instead, and the position never changes. The test
#    output will stay at 0 , 0 — a good debugging exercise!
# 2. Using + instead of - (or vice versa) -> robot moves the
#    wrong way. The expected outputs in the tests catch this.
# 3. Indentation errors when filling in the function body.
#
# Extension idea: ask "what happens if we call move_up() ten
# times?" then introduce loops as the natural next lesson.
