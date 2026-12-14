from app.models.post import Post
def get_post(db, post_id): return db.get(Post, post_id)
