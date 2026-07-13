let canvas = document.getElementById("game-canvas");
let ctx = canvas.getContext("2d");
let score = 0;
let snake = [{x: 250, y: 250}, {x: 240, y: 250}, {x: 230, y: 250}];
let food = {x: Math.floor(Math.random() * 50) * 10, y: Math.floor(Math.random() * 50) * 10};
let direction = "right";
let speed = 100;

function drawSnake() {
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    for (let i = 0; i < snake.length; i++) {
        ctx.fillStyle = "green";
        ctx.fillRect(snake[i].x, snake[i].y, 10, 10);
    }
    ctx.fillStyle = "red";
    ctx.fillRect(food.x, food.y, 10, 10);
}

function updateSnake() {
    let head = {x: snake[0].x, y: snake[0].y};
    if (direction === "right") {
        head.x += 10;
    } else if (direction === "left") {
        head.x -= 10;
    } else if (direction === "up") {
        head.y -= 10;
    } else if (direction === "down") {
        head.y += 10;
    }
    snake.unshift(head);
    if (snake[0].x === food.x && snake[0].y === food.y) {
        score++;
        food = {x: Math.floor(Math.random() * 50) * 10, y: Math.floor(Math.random() * 50) * 10};
    } else {
        snake.pop();
    }
    drawSnake();
    if (snake[0].x < 0 || snake[0].x > 490 || snake[0].y < 0 || snake[0].y > 490 || checkCollision()) {
        document.getElementById("score").innerHTML = "Game Over! Your score is " + score;
        clearInterval(interval);
    }
}

function checkCollision() {
    for (let i = 1; i < snake.length; i++) {
        if (snake[0].x === snake[i].x && snake[0].y === snake[i].y) {
            return true;
        }
    }
    return false;
}

document.addEventListener("keydown", function(e) {
    if (e.key === "ArrowRight" && direction !== "left") {
        direction = "right";
    } else if (e.key === "ArrowLeft" && direction !== "right") {
        direction = "left";
    } else if (e.key === "ArrowUp" && direction !== "down") {
        direction = "up";
    } else if (e.key === "ArrowDown" && direction !== "up") {
        direction = "down";
    }
});

let interval = setInterval(updateSnake, speed);