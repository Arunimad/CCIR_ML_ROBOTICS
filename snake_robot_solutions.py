# ------------------------------------------
#  SNAKE ROBOT CHALLENGE — SOLUTIONS
#  (Teacher copy)
# ------------------------------------------

WIDTH = 10
HEIGHT = 8

snake = [[4, 3], [3, 3], [2, 3]]


# ==========================================
#  ROBOT LIBRARY (provided to students as-is)
# ==========================================

def move_snake(dx, dy):
    head_x = snake[0][0]
    head_y = snake[0][1]
    new_head = [head_x + dx, head_y + dy]
    snake.insert(0, new_head)
    snake.pop()

def draw_grid():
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


# ---------- EXAMPLE (was already done) ----------
def move_up():
    move_snake(0, 1)
    print("Snake moved UP")


# ---------- TODO 1: SOLUTION ----------
def move_down():
    move_snake(0, -1)
    print("Snake moved DOWN")


# ---------- TODO 2: SOLUTION ----------
def move_right():
    move_snake(1, 0)
    print("Snake moved RIGHT")


# ---------- TODO 3: SOLUTION ----------
def move_left():
    move_snake(-1, 0)
    print("Snake moved LEFT")


# ------------------------------------------
#  TESTS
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


# ------------------------------------------
#  BONUS CHALLENGE SOLUTIONS
# ------------------------------------------

# Bonus 1: wave / serpentine movement
def slither_right():
    move_up()
    move_right()
    move_right()
    move_down()
    move_right()
    move_right()
    draw_grid()

# Nice tie-in: this up-across-down-across pattern is
# genuinely how snake robots travel — a wave passed
# along the body. Calling slither_right() repeatedly
# shows the wave clearly.

slither_right()
slither_right()


# Bonus 2: growing the snake
def grow():
    head_x = snake[0][0]
    head_y = snake[0][1]
    new_head = [head_x + 1, head_y]
    snake.insert(0, new_head)
    # NO snake.pop() -> tail stays -> snake gets longer!
    print("Snake grew! Length is now", len(snake))

grow()
draw_grid()

# Bonus 3: moving off the edge
# The snake simply disappears from the drawing — its
# coordinates go outside 0..WIDTH-1 / 0..HEIGHT-1, so
# draw_grid() never prints them. The position still
# exists in the list; the drawing just can't show it.
# Great discussion: real robots need boundary checks
# too (walls, cliffs, cable length...).


# ------------------------------------------
#  TEACHER NOTES
# ------------------------------------------
# Common mistakes to watch for:
# 1. Swapping dx and dy, e.g. move_snake(1, 0) for UP.
#    The visual grid makes this instantly obvious —
#    that's the point of the visualisation!
# 2. Wrong sign (+1 vs -1). Again visible on the grid.
# 3. Forgetting the print() line — works, but ask them
#    why feedback messages are useful in real robots.
#
# Teaching beats:
# - Emphasise they are USING move_snake() without
#   needing to understand its insides — exactly like
#   importing a robotics library. Understanding comes
#   later.
# - The "body follows head" behaviour (insert new head,
#   remove tail) is worth showing on the whiteboard
#   with 3 sticky notes.
# - slither_right() is the moment to mention soft
#   robotics: snake robots, robot worms and eels all
#   move by passing a wave down the body.
# - Natural next lesson: loops ("call move_right() 5
#   times without writing it 5 times").
