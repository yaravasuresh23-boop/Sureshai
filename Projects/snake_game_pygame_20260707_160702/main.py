import pygame
import sys
import time
import random

# Game Variables
BLOCK_SIZE = 20
FPS = 10

# Colors
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)

class SnakeGame:
    def __init__(self, width=800, height=600):
        self.width = width
        self.height = height
        self.display = pygame.display.set_mode((width, height))
        self.clock = pygame.time.Clock()
        self.reset_game()

    def reset_game(self):
        self.snake_pos = [100, 50]
        self.snake_body = [[100, 50], [90, 50], [80, 50]]
        self.food_pos = self.set_new_food_pos()
        self.direction = 'RIGHT'
        self.score = 0

    def set_new_food_pos(self):
        return [random.randrange(1, (self.width//BLOCK_SIZE)) * BLOCK_SIZE, 
                random.randrange(1, (self.height//BLOCK_SIZE)) * BLOCK_SIZE]

    def play_game(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP and self.direction != 'DOWN':
                        self.direction = 'UP'
                    elif event.key == pygame.K_DOWN and self.direction != 'UP':
                        self.direction = 'DOWN'
                    elif event.key == pygame.K_LEFT and self.direction != 'RIGHT':
                        self.direction = 'LEFT'
                    elif event.key == pygame.K_RIGHT and self.direction != 'LEFT':
                        self.direction = 'RIGHT'

            self.move_snake()
            self.check_collision()
            self.update_display()

    def move_snake(self):
        if self.direction == 'UP':
            self.snake_pos[1] -= BLOCK_SIZE
        elif self.direction == 'DOWN':
            self.snake_pos[1] += BLOCK_SIZE
        elif self.direction == 'LEFT':
            self.snake_pos[0] -= BLOCK_SIZE
        elif self.direction == 'RIGHT':
            self.snake_pos[0] += BLOCK_SIZE

        self.snake_body.insert(0, list(self.snake_pos))
        if self.snake_pos == self.food_pos:
            self.score += 1
            self.food_pos = self.set_new_food_pos()
        else:
            self.snake_body.pop()

    def check_collision(self):
        if (self.snake_pos[0] < 0 or 
            self.snake_pos[0] > self.width - BLOCK_SIZE or 
            self.snake_pos[1] < 0 or 
            self.snake_pos[1] > self.height - BLOCK_SIZE):
            self.reset_game()
        for block in self.snake_body[1:]:
            if self.snake_pos == block:
                self.reset_game()

    def update_display(self):
        self.display.fill(BLACK)
        for pos in self.snake_body:
            pygame.draw.rect(self.display, GREEN, pygame.Rect(pos[0], pos[1], BLOCK_SIZE, BLOCK_SIZE))
        pygame.draw.rect(self.display, RED, pygame.Rect(self.food_pos[0], self.food_pos[1], BLOCK_SIZE, BLOCK_SIZE))
        font = pygame.font.Font(None, 36)
        text = font.render(f'Score: {self.score}', True, WHITE)
        self.display.blit(text, (10, 10))
        pygame.display.update()
        self.clock.tick(FPS)

def main():
    pygame.init()
    game = SnakeGame()
    game.play_game()

if __name__ == '__main__':
    main()