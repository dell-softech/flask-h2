def test_index_returns_200(client):
    assert client.get("/").status_code == 200


def test_index_returns_greeting(client):
    assert b"Hello, DevOps World!" in client.get("/").data


def test_note_can_be_saved(app):
    from app import Note, db

    db.session.add(Note(content="Test note"))
    db.session.commit()
    assert Note.query.first().content == "Test note"
