"""
Community Forum endpoints
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
from app.db.database import get_db
from app.models.user import User
from app.models.extended import ForumPost, ForumComment
from app.api.v1.endpoints.auth import get_current_user
from typing import Optional

router = APIRouter()


class PostCreate(BaseModel):
    title: str
    content: str
    category: Optional[str] = None
    region: Optional[str] = None
    crop_name: Optional[str] = None


class PostResponse(BaseModel):
    id: int
    user_id: int
    username: str
    title: str
    content: str
    category: Optional[str]
    region: Optional[str]
    crop_name: Optional[str]
    upvotes: int
    views: int
    is_pinned: bool
    created_at: datetime
    updated_at: Optional[datetime]
    comment_count: int = 0
    
    class Config:
        from_attributes = True


class CommentCreate(BaseModel):
    content: str


class CommentResponse(BaseModel):
    id: int
    post_id: int
    user_id: int
    username: str
    content: str
    upvotes: int
    created_at: datetime
    
    class Config:
        from_attributes = True


@router.post("/posts", response_model=PostResponse)
async def create_post(
    post: PostCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Create a new forum post"""
    db_post = ForumPost(
        user_id=current_user.id,
        **post.dict()
    )
    db.add(db_post)
    db.commit()
    db.refresh(db_post)
    
    # Get username
    post_response = PostResponse(
        **db_post.__dict__,
        username=current_user.username,
        comment_count=0
    )
    return post_response


@router.get("/posts", response_model=List[PostResponse])
async def get_posts(
    category: Optional[str] = None,
    crop_name: Optional[str] = None,
    region: Optional[str] = None,
    limit: int = 20,
    skip: int = 0,
    db: Session = Depends(get_db)
):
    """Get forum posts"""
    query = db.query(ForumPost)
    
    if category:
        query = query.filter(ForumPost.category == category)
    if crop_name:
        query = query.filter(ForumPost.crop_name == crop_name)
    if region:
        query = query.filter(ForumPost.region == region)
    
    posts = query.order_by(
        ForumPost.is_pinned.desc(),
        ForumPost.created_at.desc()
    ).offset(skip).limit(limit).all()
    
    # Get usernames and comment counts
    result = []
    for post in posts:
        user = db.query(User).filter(User.id == post.user_id).first()
        comment_count = db.query(ForumComment).filter(ForumComment.post_id == post.id).count()
        result.append(PostResponse(
            **post.__dict__,
            username=user.username if user else "Unknown",
            comment_count=comment_count
        ))
    
    return result


@router.get("/posts/{post_id}", response_model=PostResponse)
async def get_post(
    post_id: int,
    db: Session = Depends(get_db)
):
    """Get a specific forum post"""
    post = db.query(ForumPost).filter(ForumPost.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    
    # Increment views
    post.views += 1
    db.commit()
    
    user = db.query(User).filter(User.id == post.user_id).first()
    comment_count = db.query(ForumComment).filter(ForumComment.post_id == post.id).count()
    
    return PostResponse(
        **post.__dict__,
        username=user.username if user else "Unknown",
        comment_count=comment_count
    )


@router.post("/posts/{post_id}/comments", response_model=CommentResponse)
async def create_comment(
    post_id: int,
    comment: CommentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Add a comment to a post"""
    post = db.query(ForumPost).filter(ForumPost.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    
    db_comment = ForumComment(
        post_id=post_id,
        user_id=current_user.id,
        content=comment.content
    )
    db.add(db_comment)
    db.commit()
    db.refresh(db_comment)
    
    return CommentResponse(
        **db_comment.__dict__,
        username=current_user.username
    )


@router.get("/posts/{post_id}/comments", response_model=List[CommentResponse])
async def get_comments(
    post_id: int,
    db: Session = Depends(get_db)
):
    """Get comments for a post"""
    comments = db.query(ForumComment).filter(
        ForumComment.post_id == post_id
    ).order_by(ForumComment.created_at).all()
    
    result = []
    for comment in comments:
        user = db.query(User).filter(User.id == comment.user_id).first()
        result.append(CommentResponse(
            **comment.__dict__,
            username=user.username if user else "Unknown"
        ))
    
    return result


@router.post("/posts/{post_id}/upvote")
async def upvote_post(
    post_id: int,
    db: Session = Depends(get_db)
):
    """Upvote a post"""
    post = db.query(ForumPost).filter(ForumPost.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    
    post.upvotes += 1
    db.commit()
    return {"message": "Post upvoted", "upvotes": post.upvotes}

