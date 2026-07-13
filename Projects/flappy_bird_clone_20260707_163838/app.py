from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy
import pygame
import sys

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///app.db"
db = SQLAlchemy(app)

class Score(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    score = db.Column(db.Integer, nullable=False)

with app.app_context():
    db.create_all()

class Bird:
    def __init__(self):
        self.x = 100
        self.y = 100
        self.velocity = 0

    def update(self):
        self.velocity += 0.5
        self.y += self.velocity

    def jump(self):
        self.velocity = -10

class Pipe:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.gap = 150
        self.width = 50

    def update(self):
        self.x -= 2

def draw_text(text, font, color, surface, x, y):
    text_obj = font.render(text, 1, color)
    text_rect = text_obj.get_rect()
    text_rect.topleft = (x, y)
    surface.blit(text_obj, text_rect)

def main():
    pygame.init()
    clock = pygame.time.Clock()
    font = pygame.font.SysFont("Arial", 30)

    bird = Bird()
    pipe = Pipe(500, 200)

    score = 0
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    bird.jump()

        screen = pygame.display.set_mode((800, 600))
        pygame.display.set_caption("Flappy Bird")

        screen.fill((135, 206, 235))

        bird.update()
        pipe.update()

        pygame.draw.circle(screen, (255, 255, 255), (int(bird.x), int(bird.y)), 20)
        pygame.draw.rect(screen, (0, 255, 0), (pipe.x, 0, pipe.width, pipe.y))
        pygame.draw.rect(screen, (0, 255, 0), (pipe.x, pipe.y + pipe.gap, pipe.width, 600 - pipe.y - pipe.gap))

        draw_text(str(score), font, (0, 0, 0), screen, 10, 10)

        if bird.y > 600 or bird.y < 0:
            running = False
        if pipe.x < bird.x + 20 and pipe.x + pipe.width > bird.x - 20:
            if bird.y < pipe.y or bird.y > pipe.y + pipe.gap:
                running = False

        if pipe.x < -50:
            pipe.x = 500
            score += 1
            new_score = Score(score=score)
            db.session.add(new_score)
            db.session.commit()

        pygame.display.update()
        clock.tick(60)

    pygame.quit()
    sys.exit()

@app.route("/")
def index():
    return render_template("index.html")

if __name__ == "__main__":
    main()