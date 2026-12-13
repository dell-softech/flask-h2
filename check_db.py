from app import Note, app, db

with app.app_context():
    # Создаём новую заметку
    new_note = Note(content="PostgreSQL is now connected to Flask!")
    db.session.add(new_note)
    db.session.commit()
    print("✅ Заметка успешно добавлена в базу данных!")

    # Проверяем, что она там есть
    notes = Note.query.all()
    print(f"📋 Всего заметок в базе: {len(notes)}")
    for note in notes:
        print(f"  - ID: {note.id}, Текст: {note.content}")
