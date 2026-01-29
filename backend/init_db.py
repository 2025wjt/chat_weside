from database.config import engine, Base, SessionLocal
from database.models import User, Room


def init_db():
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()
    try:
        if not db.query(Room).filter(Room.name == "general").first():
            general_room = Room(name="general", is_private=False)
            db.add(general_room)
            db.commit()
            print("Created general room")
    finally:
        db.close()


if __name__ == "__main__":
    init_db()
    print("Database initialized successfully")
