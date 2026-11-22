from constants import WINDOW_WIDTH, WINDOW_HEIGHT, PADDLE_HEIGHT, BALL_RADIUS, BALL_SPEED, BALL_SOUND
from paddle import Paddle
import pygame
import random


class Ball:

    def __init__(self, left_paddle: Paddle, right_paddle: Paddle):
        self.left_paddle  = left_paddle
        self.right_paddle = right_paddle

        self.sound = pygame.mixer.Sound(BALL_SOUND)
        self.mute = False

        self._reset(random.choice([1, -1]))

    def _reset(self, dx: int):
        self.x, self.y = WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2
        self.dx, self.dy = dx, random.choice([1, -1])

        # Tells Game class to start 3 second countdown
        self.static = True

    def move(self):
        self.static = False
        play_sound = False

        if self._hit_left_edge():
            self.right_paddle.score += 1
            self._reset(1)
        elif self._hit_right_edge():
            self.left_paddle.score += 1
            self._reset(-1)
        elif self._hit_top_or_bottom_edge():
            play_sound = True
            self.dy *= -1
        elif self._hit_left_paddle():
            play_sound = True
            self.dx = 1
        elif self._hit_right_paddle():
            play_sound = True
            self.dx = -1

        if not self.static:
            self.x += self.dx * BALL_SPEED
            self.y += self.dy * BALL_SPEED

        if play_sound and not self.mute:
            self.sound.play()

    def _hit_left_edge(self) -> bool:
        return self._left <= 0

    def _hit_right_edge(self) -> bool:
        return self._right >= WINDOW_WIDTH

    def _hit_top_or_bottom_edge(self) -> bool:
        return self._top <= 0 or self._bottom >= WINDOW_HEIGHT

    def _hit_left_paddle(self) -> bool:
        paddle = self.left_paddle
        return paddle.front - BALL_SPEED < self._left <= paddle.front \
            and paddle.y < self.y < paddle.y + PADDLE_HEIGHT

    def _hit_right_paddle(self) -> bool:
        paddle = self.right_paddle
        return paddle.front <= self._right < paddle.front + BALL_SPEED \
            and paddle.y < self.y < paddle.y + PADDLE_HEIGHT

    @property
    def _left(self) -> int:
        return self.x - BALL_RADIUS

    @property
    def _right(self) -> int:
        return self.x + BALL_RADIUS

    @property
    def _top(self) -> int:
        return self.y - BALL_RADIUS

    @property
    def _bottom(self) -> int:
        return self.y + BALL_RADIUS
