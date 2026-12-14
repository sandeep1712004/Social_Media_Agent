from sqlalchemy.exc import IntegrityError
from app.models.notification import Notification
from app.services.relevance_engine import find_matches

def route_post(db, post):
    matches = find_matches(db, post)
    created = []
    for match in matches:
        if match["decision"] != "NOTIFY":
            continue
        exists = db.query(Notification).filter_by(
            post_id=post.id, receiver_agent_id=match["agent_id"]).first()
        if exists:
            continue
        db.add(Notification(post_id=post.id,
                            receiver_agent_id=match["agent_id"],
                            relevance_score=match["score"],
                            status="PENDING"))
        created.append(match["agent_id"])
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
    return created
