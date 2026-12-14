from app.models.comment import Comment
def list_for_post(db, post_id):
    return db.query(Comment).filter_by(post_id=post_id).all()
