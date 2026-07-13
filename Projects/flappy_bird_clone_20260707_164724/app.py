from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
import pygame
import sys
import random

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///app.db"
db = SQLAlchemy(app)

class Score(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    score = db.Column(db.Integer, nullable=False)

    def __repr__(self):
        return f"Score('{self.score}')"

with app.app_context():
    db.create_all()

pygame.init()
pygame.display.set_caption("Flappy Bird Clone")
screen_width = 288
screen_height = 512
screen = pygame.display.set_mode((screen_width, screen_height))
clock = pygame.time.Clock()

class Bird:
    def __init__(self):
        self.x = 50
        self.y = screen_height // 2
        self.velocity = 0
        self.size = 20

    def draw(self):
        pygame.draw.rect(screen, (255, 255, 255), (self.x, self.y, self.size, self.size))

    def update(self):
        self.velocity += 0.1
        self.y += self.velocity

        if self.y + self.size > screen_height:
            self.y = screen_height - self.size

class Pipe:
    def __init__(self, x, gap_y, gap_size):
        self.x = x
        self.gap_y = gap_y
        self.gap_size = gap_size
        self.width = 50

    def draw(self):
        pygame.draw.rect(screen, (0, 255, 0), (self.x, 0, self.width, self.gap_y))
        pygame.draw.rect(screen, (0, 255, 0), (self.x, self.gap_y + self.gap_size, self.width, screen_height))

    def update(self):
        self.x -= 2

def draw_text(text, x, y):
    font = pygame.font.Font(None, 36)
    text_surface = font.render(text, True, (255, 255, 255))
    screen.blit(text_surface, (x, y))

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/play', methods=['GET', 'POST'])
def play():
    bird = Bird()
    pipes = [Pipe(300, 100, 150)]
    score = 0

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    bird.velocity = -5

        screen.fill((0, 0, 0))

        bird.draw()
        bird.update()

        for pipe in pipes:
            pipe.draw()
            pipe.update()

            if pipe.x + pipe.width < bird.x and pipe.x + pipe.width > bird.x - 2:
                score += 1

            if (pipe.x < bird.x + bird.size and pipe.x + pipe.width > bird.x and
                (bird.y < pipe.gap_y or bird.y + bird.size > pipe.gap_y + pipe.gap_size)):
                running = False

        if pipes[-1].x < 150:
            pipes.append(Pipe(300, random.randint(50, 250), 150))

        if pipes[0].x < -50:
            pipes.pop(0)

        draw_text(str(score), screen_width // 2, 50)

        pygame.display.update()
        clock.tick(60)

    new_score = Score(score=score)
    db.session.add(new_score)
    db.session.commit()

    return redirect(url_for('index'))

@app.route('/scores')
def scores():
    scores = Score.query.all()
    return render_template('scores.html', scores=scores)

@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404

if __name__ == '__main__':
    app.run(debug=True)