# ------------------------------------------
#  SNAKE ROBOT CHALLENGE
# ------------------------------------------
# Real snake robots move by sending commands
# to their body, and the body FOLLOWS the head.
#
# Our snake lives on a grid:
#   @  = the snake's head
#   o  = the snake's body
#   .  = empty space
#
# Your job: complete the movement functions!
# ------------------------------------------

# The size of the world
WIDTH = 10
HEIGHT = 8

# The snake's body: a list of [x, y] positions.
# The FIRST one is the head.
snake = [[4, 3], [3, 3], [2, 3]]


# ==========================================
#  ROBOT LIBRARY — already written for you
#  (you don't need to change anything here,
#   just like using a real robotics library!)
# ==========================================

def move_snake(dx, dy):
    """Moves the snake: the head moves by (dx, dy)
    and the body follows the head."""
    head_x = snake[0][0]
    head_y = snake[0][1]
    new_head = [head_x + dx, head_y + dy]
    snake.insert(0, new_head)   # new head at the front
    snake.pop()                 # tail follows along

def draw_grid():
    """Draws the world with the snake in it."""
    print()
    for y in range(HEIGHT - 1, -1, -1):
        row = ""
        for x in range(WIDTH):
            if [x, y] == snake[0]:
                row = row + " @"
            elif [x, y] in snake:
                row = row + " o"
            else:
                row = row + " ."
        print(row)
    print()

# ==========================================
#  END OF LIBRARY
# ==========================================


# ---------- EXAMPLE (already done for you) ----------
# dx = change in x (left/right)
# dy = change in y (up/down)
def move_up():
    move_snake(0, 1)
    print("Snake moved UP")


# ---------- TODO 1: complete this function ----------
def move_down():
    # HINT: down means y gets SMALLER. x does not change.
    # Write your code here (one line using move_snake):



# ---------- TODO 2: complete this function ----------
def move_right():
    # HINT: right means x gets BIGGER. y does not change.
    # Write your code here:



# ---------- TODO 3: complete this function ----------
def move_left():
    # HINT: left means x gets SMALLER. y does not change.
    # Write your code here:



# ------------------------------------------
#  TEST YOUR SNAKE!
# ------------------------------------------
print("Starting position:")
draw_grid()

move_right()
draw_grid()

move_up()
draw_grid()

move_up()
move_left()
draw_grid()

# Watch carefully: does the BODY follow the HEAD?


# ------------------------------------------
#  BONUS CHALLENGES (for fast finishers)
# ------------------------------------------
# 1. Write a function slither_right() that makes the
#    snake move in a WAVE: up, right, right, down,
#    right, right — just like a real snake robot!
#    Call it a few times and watch the movement.
#
# 2. Write a function grow() that makes the snake
#    one segment LONGER.
#    HINT: look inside move_snake(). What happens
#    if the tail does NOT get removed?
#
# 3. What happens if the snake moves off the edge
#    of the grid? Can you explain why?
