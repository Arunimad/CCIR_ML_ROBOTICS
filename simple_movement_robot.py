# ------------------------------------------
#  ROBOT MOVEMENT CHALLENGE
# ------------------------------------------
# Your robot lives on a grid.
# Its position is stored in two variables:
#   robot_x  -> how far LEFT/RIGHT it is
#   robot_y  -> how far UP/DOWN it is
#
# Your job: complete the movement functions
# so the robot can move in all 4 directions!
# ------------------------------------------

# The robot's starting position
robot_x = 0
robot_y = 0

# How far the robot moves in one step
step = 1


# ---------- EXAMPLE (already done for you) ----------
def move_up():
    global robot_y
    robot_y = robot_y + step
    print("Robot moved UP")


# ---------- TODO 1: complete this function ----------
def move_down():
    global robot_y
    # HINT: moving down means robot_y should get SMALLER
    # Write your code here:



# ---------- TODO 2: complete this function ----------
def move_right():
    global robot_x
    # HINT: moving right means robot_x should get BIGGER
    # Write your code here:



# ---------- TODO 3: complete this function ----------
def move_left():
    global robot_x
    # HINT: moving left means robot_x should get SMALLER
    # Write your code here:



# ---------- This function is done for you ----------
def show_position():
    print("Robot is at position:", robot_x, ",", robot_y)


# ------------------------------------------
#  TEST YOUR ROBOT!
# ------------------------------------------
show_position()      # should print 0 , 0

move_up()
move_up()
move_right()
show_position()      # should print 1 , 2

move_down()
move_left()
show_position()      # should print 0 , 1


# ------------------------------------------
#  BONUS CHALLENGES (for fast finishers)
# ------------------------------------------
# 1. Change 'step' to 2. What happens?
# 2. Write a function move_up_by(amount) that
#    moves the robot UP by any amount you give it.
# 3. Write a function go_home() that puts the
#    robot back at position 0 , 0.
