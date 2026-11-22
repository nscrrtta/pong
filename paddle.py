from constants import WINDOW_WIDTH, PADDLE_WIDTH, PADDLE_DEPTH, PADDLE_MAX_Y


class Paddle:

    def __init__(self, left: bool):
        self.x = PADDLE_DEPTH if left else WINDOW_WIDTH - PADDLE_WIDTH - PADDLE_DEPTH
        self.y = PADDLE_MAX_Y // 2

        # x coordinate of the side facing the ball
        self.front = self.x + PADDLE_WIDTH if left else self.x
        self.score = 0
