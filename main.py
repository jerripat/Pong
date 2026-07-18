import tkinter as tk
import random


# ==========================================
# Game Settings
# ==========================================

WIDTH = 800
HEIGHT = 500

PADDLE_WIDTH = 15
PADDLE_HEIGHT = 100
PADDLE_SPEED = 25

BALL_SIZE = 20

WINNING_SCORE = 10


# ==========================================
# Create Window
# ==========================================

root = tk.Tk()

root.title("Python Pong")
root.geometry(f"{WIDTH}x{HEIGHT}")
root.resizable(False, False)


# ==========================================
# Create Canvas
# ==========================================

canvas = tk.Canvas(
    root,
    width=WIDTH,
    height=HEIGHT,
    bg="black",
    highlightthickness=0
)

canvas.pack()


# ==========================================
# Draw Center Line
# ==========================================

canvas.create_line(
    WIDTH // 2,
    0,
    WIDTH // 2,
    HEIGHT,
    fill="white",
    width=3,
    dash=(10, 10)
)


# ==========================================
# Create Player Paddle
# ==========================================

player = canvas.create_rectangle(
    30,
    HEIGHT // 2 - PADDLE_HEIGHT // 2,
    30 + PADDLE_WIDTH,
    HEIGHT // 2 + PADDLE_HEIGHT // 2,
    fill="white"
)


# ==========================================
# Create Computer Paddle
# ==========================================

computer = canvas.create_rectangle(
    WIDTH - 30 - PADDLE_WIDTH,
    HEIGHT // 2 - PADDLE_HEIGHT // 2,
    WIDTH - 30,
    HEIGHT // 2 + PADDLE_HEIGHT // 2,
    fill="white"
)


# ==========================================
# Create Ball
# ==========================================

ball = canvas.create_oval(
    WIDTH // 2 - BALL_SIZE // 2,
    HEIGHT // 2 - BALL_SIZE // 2,
    WIDTH // 2 + BALL_SIZE // 2,
    HEIGHT // 2 + BALL_SIZE // 2,
    fill="white"
)


# ==========================================
# Score Variables
# ==========================================

player_score = 0
computer_score = 0


# ==========================================
# Score Display
# ==========================================

score_text = canvas.create_text(
    WIDTH // 2,
    40,
    text="0     0",
    fill="white",
    font=("Arial", 30, "bold")
)


# ==========================================
# Game Message
# ==========================================

message_text = canvas.create_text(
    WIDTH // 2,
    HEIGHT // 2,
    text="",
    fill="yellow",
    font=("Arial", 28, "bold"),
    justify="center"
)


# ==========================================
# Ball Movement
# ==========================================

ball_speed_x = random.choice([-5, 5])
ball_speed_y = random.choice([-4, 4])


# ==========================================
# Game State
# ==========================================

game_over = False


# ==========================================
# Update Score
# ==========================================

def update_score():
    canvas.itemconfig(
        score_text,
        text=f"{player_score}     {computer_score}"
    )


# ==========================================
# Reset Ball
# ==========================================

def reset_ball():

    global ball_speed_x
    global ball_speed_y

    # Move ball back to center
    canvas.coords(
        ball,
        WIDTH // 2 - BALL_SIZE // 2,
        HEIGHT // 2 - BALL_SIZE // 2,
        WIDTH // 2 + BALL_SIZE // 2,
        HEIGHT // 2 + BALL_SIZE // 2
    )

    # Random direction
    ball_speed_x = random.choice([-5, 5])
    ball_speed_y = random.choice([-4, 4])


# ==========================================
# Move Player Up
# ==========================================

def move_up(event=None):

    if game_over:
        return

    position = canvas.coords(player)

    # Make sure paddle does not leave screen
    if position[1] > 0:

        canvas.move(
            player,
            0,
            -PADDLE_SPEED
        )


# ==========================================
# Move Player Down
# ==========================================

def move_down(event=None):

    if game_over:
        return

    position = canvas.coords(player)

    # Make sure paddle does not leave screen
    if position[3] < HEIGHT:

        canvas.move(
            player,
            0,
            PADDLE_SPEED
        )


# ==========================================
# Computer AI
# ==========================================

def move_computer():

    ball_position = canvas.coords(ball)
    computer_position = canvas.coords(computer)

    ball_center = (
        ball_position[1] +
        ball_position[3]
    ) / 2

    computer_center = (
        computer_position[1] +
        computer_position[3]
    ) / 2

    speed = 4

    if ball_center < computer_center:

        if computer_position[1] > 0:

            canvas.move(
                computer,
                0,
                -speed
            )

    elif ball_center > computer_center:

        if computer_position[3] < HEIGHT:

            canvas.move(
                computer,
                0,
                speed
            )


# ==========================================
# Check Paddle Collision
# ==========================================

def check_collision():

    global ball_speed_x

    ball_position = canvas.coords(ball)

    player_position = canvas.coords(player)

    computer_position = canvas.coords(computer)


    # --------------------------------------
    # Player Paddle Collision
    # --------------------------------------

    if (
        ball_position[0] <= player_position[2]
        and ball_position[2] >= player_position[0]
        and ball_position[3] >= player_position[1]
        and ball_position[1] <= player_position[3]
        and ball_speed_x < 0
    ):

        ball_speed_x *= -1.05


    # --------------------------------------
    # Computer Paddle Collision
    # --------------------------------------

    if (
        ball_position[2] >= computer_position[0]
        and ball_position[0] <= computer_position[2]
        and ball_position[3] >= computer_position[1]
        and ball_position[1] <= computer_position[3]
        and ball_speed_x > 0
    ):

        ball_speed_x *= -1.05


# ==========================================
# Check Winner
# ==========================================

def check_winner():

    global game_over

    if player_score >= WINNING_SCORE:

        game_over = True

        canvas.itemconfig(
            message_text,
            text="YOU WIN!\n\nPress R to Restart"
        )

        return True


    if computer_score >= WINNING_SCORE:

        game_over = True

        canvas.itemconfig(
            message_text,
            text="COMPUTER WINS!\n\nPress R to Restart"
        )

        return True


    return False


# ==========================================
# Restart Game
# ==========================================

def restart_game(event=None):

    global player_score
    global computer_score
    global game_over

    if not game_over:
        return


    player_score = 0
    computer_score = 0

    game_over = False


    update_score()


    canvas.itemconfig(
        message_text,
        text=""
    )


    # Reset player paddle
    canvas.coords(
        player,
        30,
        HEIGHT // 2 - PADDLE_HEIGHT // 2,
        30 + PADDLE_WIDTH,
        HEIGHT // 2 + PADDLE_HEIGHT // 2
    )


    # Reset computer paddle
    canvas.coords(
        computer,
        WIDTH - 30 - PADDLE_WIDTH,
        HEIGHT // 2 - PADDLE_HEIGHT // 2,
        WIDTH - 30,
        HEIGHT // 2 + PADDLE_HEIGHT // 2
    )


    reset_ball()

    game_loop()


# ==========================================
# Main Game Loop
# ==========================================

def game_loop():

    global player_score
    global computer_score
    global ball_speed_x
    global ball_speed_y


    if game_over:
        return


    # --------------------------------------
    # Move Ball
    # --------------------------------------

    canvas.move(
        ball,
        ball_speed_x,
        ball_speed_y
    )


    # --------------------------------------
    # Move Computer
    # --------------------------------------

    move_computer()


    # Get ball position

    ball_position = canvas.coords(ball)


    # --------------------------------------
    # Top Wall Collision
    # --------------------------------------

    if ball_position[1] <= 0:

        ball_speed_y = abs(ball_speed_y)


    # --------------------------------------
    # Bottom Wall Collision
    # --------------------------------------

    if ball_position[3] >= HEIGHT:

        ball_speed_y = -abs(ball_speed_y)


    # --------------------------------------
    # Paddle Collision
    # --------------------------------------

    check_collision()


    # --------------------------------------
    # Computer Scores
    # Ball passes left side
    # --------------------------------------

    if ball_position[2] < 0:

        computer_score += 1

        update_score()

        if check_winner():
            return

        reset_ball()


    # --------------------------------------
    # Player Scores
    # Ball passes right side
    # --------------------------------------

    elif ball_position[0] > WIDTH:

        player_score += 1

        update_score()

        if check_winner():
            return

        reset_ball()


    # --------------------------------------
    # Run Again
    # --------------------------------------

    root.after(
        16,
        game_loop
    )


# ==========================================
# Keyboard Controls
# ==========================================

root.bind(
    "<w>",
    move_up
)

root.bind(
    "<W>",
    move_up
)

root.bind(
    "<s>",
    move_down
)

root.bind(
    "<S>",
    move_down
)

root.bind(
    "<Up>",
    move_up
)

root.bind(
    "<Down>",
    move_down
)

root.bind(
    "<r>",
    restart_game
)

root.bind(
    "<R>",
    restart_game
)


# ==========================================
# Start Game
# ==========================================

game_loop()


# ==========================================
# Run Program
# ==========================================

root.mainloop()