from app.database.connection import Base, engine
from app.models import agent, agent_interest, subscription, post, notification, comment, notification_feedback

def init_db():
    Base.metadata.create_all(bind=engine)
