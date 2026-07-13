from .app import app
from .config import Config
from .models import User, Post

app.config.from_object(Config)