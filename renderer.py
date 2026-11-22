from constants import *
from paddle import Paddle
from game import Game
import pygame


class GameRenderer:

    def __init__(self, window: pygame.Surface, game: Game):
        self.window = window
        self.game = game

        # Countdown before each serve
        self.countdown_texts = [Text(n, center=COUNTDOWN_CENTER) for n in '321']

        # Score text, updated only when the score changes
        self._update_score_text()

    def draw(self):
        self.window.fill(BG_COLOUR)

        self.score_text.draw(self.window)

        self._draw_paddle(self.game.left_paddle)
        self._draw_paddle(self.game.right_paddle)

        countdown = self.game.countdown
        if countdown == 3000:
            self._update_score_text()
        if countdown > 2000:
            self.countdown_texts[0].draw(self.window)
        elif countdown > 1000:
            self.countdown_texts[1].draw(self.window)
        elif countdown > 0:
            self.countdown_texts[2].draw(self.window)
        else:
            self._draw_ball()

    def _draw_paddle(self, paddle: Paddle):
        top = paddle.y + PADDLE_DRAW_INSET
        height = PADDLE_HEIGHT - 2 * PADDLE_DRAW_INSET
        rect = pygame.Rect(paddle.x, top, PADDLE_WIDTH, height)
        pygame.draw.rect(self.window, FG_COLOUR, rect)

    def _draw_ball(self):
        center = self.game.ball.x, self.game.ball.y
        pygame.draw.circle(self.window, FG_COLOUR, center, BALL_RADIUS)

    def _update_score_text(self):
        left, right = self.game.left_paddle.score, self.game.right_paddle.score
        self.score_text = Text(f'{left} - {right}', center=SCORE_CENTER)


class Text:

    def __init__(self, text: str, **rect_kwargs):
        font = pygame.font.Font(None, FONT_SIZE)
        self.surface = font.render(text, True, FG_COLOUR)
        self.rect = self.surface.get_rect(**rect_kwargs)

    def draw(self, window: pygame.Surface):
        window.blit(self.surface, self.rect)
