from typing import Optional

from sqlalchemy.orm import Session, joinedload

from models.post import Post
from core.config import settings


class PostService:
    def __init__(self, db: Session):
        self.db = db

    def get_posts(self, page: int = 1, cat: Optional[str] = None) -> dict:
        """Get paginated posts, optionally filtered by category slug."""
        query = self.db.query(Post)

        if cat:
            query = query.filter(Post.cat_slug == cat)

        count = query.count()

        posts = (
            query
            .order_by(Post.created_at.desc())
            .offset(settings.POSTS_PER_PAGE * (page - 1))
            .limit(settings.POSTS_PER_PAGE)
            .all()
        )

        return {"posts": posts, "count": count}

    def get_post_by_slug(self, slug: str) -> Optional[Post]:
        """Get a single post by slug and increment its view count."""
        post = (
            self.db.query(Post)
            .options(joinedload(Post.user))
            .filter(Post.slug == slug)
            .first()
        )

        if post:
            post.views += 1
            self.db.commit()
            self.db.refresh(post)

        return post

    def get_featured_post(self) -> Optional[Post]:
        """Get the post with the most views."""
        return (
            self.db.query(Post)
            .order_by(Post.views.desc())
            .first()
        )

    def get_popular_posts(self, limit: int = 10) -> list[Post]:
        """Get the top N most-viewed posts with user info."""
        return (
            self.db.query(Post)
            .options(joinedload(Post.user))
            .order_by(Post.views.desc())
            .limit(limit)
            .all()
        )

    def create_post(self, user_email: str, slug: str, title: str, desc: str,
                     cat_slug: str, img: Optional[str] = None) -> Post:
        """Create a new post."""
        post = Post(
            slug=slug,
            title=title,
            desc=desc,
            img=img,
            cat_slug=cat_slug,
            user_email=user_email,
        )
        self.db.add(post)
        self.db.commit()
        self.db.refresh(post)
        return post
