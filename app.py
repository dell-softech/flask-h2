import os

from dotenv import load_dotenv
from flask import Flask
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy

# Загружаем переменные из .env файла
load_dotenv()

# Создаём экземпляры расширений (пока без привязки к приложению)
db = SQLAlchemy()
migrate = Migrate()


def create_app():
    app = Flask(__name__)

    # Настраиваем подключение к базе данных из переменной окружения
    app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL")
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    # Привязываем расширения к приложению
    db.init_app(app)
    migrate.init_app(app, db)

    @app.route("/")
    def hello_world():
        return "Hello, DevOps World! (with PostgreSQL)"

    return app


# Создаём экземпляр приложения для запуска
app = create_app()


# --- Модель данных (пока просто для проверки) ---
class Note(db.Model):
    __tablename__ = "notes"
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.String(200), nullable=False)

    def __repr__(self):
        return f"<Note {self.id}: {self.content}>"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
