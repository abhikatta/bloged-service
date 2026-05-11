from typing import Optional

from sqlalchemy.orm import Session, joinedload

from models.comment import Comment


class CommentService:
    def __init__(self, db: Session):
        self.db = db

    def get_comments(self, post_slug: Optional[str] = None) -> list[Comment]:
        """Get comments, optionally filtered by post slug, with user info."""
        query = self.db.query(Comment).options(joinedload(Comment.user))

        if post_slug:
            query = query.filter(Comment.post_slug == post_slug)

        return query.all()

    def create_comment(self, user_email: str, desc: str, post_slug: str) -> Comment:
        """Create a new comment on a post."""
        comment = Comment(
            desc=desc,
            user_email=user_email,
            post_slug=post_slug,
        )
        self.db.add(comment)
        self.db.commit()
        self.db.refresh(comment)
        return comment
