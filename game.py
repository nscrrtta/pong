from constants import PADDLE_SPEED, PADDLE_MAX_Y, COUNTDOWN_MS
from paddle import Paddle
from ball import Ball
import pygame


class Game:

    def __init__(self):
        self.left_paddle = Paddle(True)
        self.right_paddle = Paddle(False)
        self.ball = Ball(self.left_paddle, self.right_paddle)

        # Milliseconds left before the ball is served
        self.countdown = COUNTDOWN_MS

    def handle_event(self, event: pygame.event.Event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_m:
            self.ball.mute = not self.ball.mute

    def update(self, elapsed: int):
        """Advance the game by one frame."""
        self._move_paddles()
        self._move_ball(elapsed)

    def _move_paddles(self):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_w] and self.left_paddle.y > 0:
            self.left_paddle.y -= PADDLE_SPEED
        elif keys[pygame.K_s] and self.left_paddle.y < PADDLE_MAX_Y:
            self.left_paddle.y += PADDLE_SPEED

        if keys[pygame.K_UP] and self.right_paddle.y > 0:
            self.right_paddle.y -= PADDLE_SPEED
        elif keys[pygame.K_DOWN] and self.right_paddle.y < PADDLE_MAX_Y:
            self.right_paddle.y += PADDLE_SPEED

    def _move_ball(self, elapsed: int):
        # Only move ball after countdown is complete
        if self.countdown > 0:
            self.countdown -= elapsed
            return
        self.ball.move()
        if self.ball.static:
            self.countdown = COUNTDOWN_MS
