from pathlib import Path


WINDOW_WIDTH  = 850
WINDOW_HEIGHT = 600

PADDLE_WIDTH  = 15
PADDLE_HEIGHT = 90
PADDLE_DEPTH  = 40 # Distance from edge
PADDLE_SPEED  = 10 # Increase to move faster
PADDLE_MAX_Y  = WINDOW_HEIGHT - PADDLE_HEIGHT

# Paddles are drawn this much shorter than their
# hitbox at both the top and bottom
PADDLE_DRAW_INSET = 10

BALL_RADIUS = 8
BALL_SPEED  = 7 # Increase to move faster

BALL_SOUND = Path(__file__).parent / 'ball.wav'

FPS = 60

# Milliseconds to wait before the ball is served
COUNTDOWN_MS = 3000

# Where text is rendered
SCORE_CENTER     = WINDOW_WIDTH // 2, 30
COUNTDOWN_CENTER = WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2

FONT_SIZE = 50

BG_COLOUR = (0, 0, 0)
FG_COLOUR = (255, 255, 255)
