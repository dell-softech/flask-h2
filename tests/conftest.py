import os

os.environ["DATABASE_URL"] = "sqlite:///./test.db"  # до импорта app!

import pytest

from app import create_app, db


@pytest.fixture
def app():
    application = create_app()
    with application.app_context():
        db.drop_all()
        db.create_all()
        yield application
        db.session.remove()


@pytest.fixture
def client(app):
    return app.test_client()
