from app.models.notification import Notification
def list_for_agent(db, agent_id):
    return db.query(Notification).filter_by(receiver_agent_id=agent_id).all()
