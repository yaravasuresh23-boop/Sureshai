from flask import Flask, render_template
import pygame
import sys

app = Flask(__name__)

# Initialize Pygame
pygame.init()

# Set up some constants
WIDTH, HEIGHT = 640, 480
BG_COLOR = (135, 206, 235)
PIPE_COLOR = (0, 255, 0)
BIRD_COLOR = (255, 255, 0)

# Set up the display
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))

# Set up the font
FONT = pygame.font.Font(None, 36)

# Set up the clock
CLOCK = pygame.time.Clock()

class Bird:
    def __init__(self):
        self.x = WIDTH // 2
        self.y = HEIGHT // 2
        self.vel = 0

    def update(self):
        self.vel += 0.5
        self.y += self.vel

        if self.y + 20 > HEIGHT:
            self.y = HEIGHT - 20

    def jump(self):
        self.vel = -6

class Pipe:
    def __init__(self):
        self.x = WIDTH
        self.gap_y = HEIGHT // 2
        self.gap_size = 150

    def update(self):
        self.x -= 2

    def off_screen(self):
        return self.x < -50

def draw_text(text, x, y):
    text_surface = FONT.render(text, True, (0, 0, 0))
    SCREEN.blit(text_surface, (x, y))

@app.route("/play")
def play():
    bird = Bird()
    pipe = Pipe()
    score = 0

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    bird.jump()

        SCREEN.fill(BG_COLOR)

        bird.update()
        pipe.update()

        if pipe.off_screen():
            pipe = Pipe()
            score += 1

        pygame.draw.rect(SCREEN, BIRD_COLOR, (bird.x, bird.y, 20, 20))
        pygame.draw.rect(SCREEN, PIPE_COLOR, (pipe.x, 0, 50, pipe.gap_y))
        pygame.draw.rect(SCREEN, PIPE_COLOR, (pipe.x, pipe.gap_y + pipe.gap_size, 50, HEIGHT - pipe.gap_y - pipe.gap_size))

        draw_text(f"Score: {score}", 10, 10)

        if (pipe.x < bird.x + 20 and
            pipe.x + 50 > bird.x and
            (bird.y < pipe.gap_y or bird.y + 20 > pipe.gap_y + pipe.gap_size)):
            break

        pygame.display.flip()
        CLOCK.tick(60)

    return "Game Over! Your score was " + str(score)

@app.route("/index")
def index():
    return render_template("index.html")

if __name__ == "__main__":
    app.run()