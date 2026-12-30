"""
Knowledge Base endpoints with Wikipedia API integration
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime, timedelta
from app.db.database import get_db
from app.models.extended import KnowledgeArticle, UserPreference
from app.models.user import User
from app.api.v1.endpoints.auth import get_current_user
from app.services.wikipedia_service import (
    get_crop_wikipedia_info,
    format_wikipedia_content_for_kb,
    search_wikipedia
)

router = APIRouter()


class ArticleResponse(BaseModel):
    id: int
    title: str
    content: str
    category: Optional[str]
    tags: Optional[str]
    author: Optional[str]
    views: int
    is_featured: bool
    created_at: datetime
    
    class Config:
        from_attributes = True


@router.get("/articles", response_model=List[ArticleResponse])
async def get_articles(
    category: Optional[str] = None,
    featured_only: bool = False,
    limit: int = 20,
    skip: int = 0,
    db: Session = Depends(get_db)
):
    """Get knowledge base articles"""
    query = db.query(KnowledgeArticle)
    
    if category:
        query = query.filter(KnowledgeArticle.category == category)
    
    if featured_only:
        query = query.filter(KnowledgeArticle.is_featured == True)
    
    articles = query.order_by(
        KnowledgeArticle.is_featured.desc(),
        KnowledgeArticle.created_at.desc()
    ).offset(skip).limit(limit).all()
    
    return articles


@router.get("/articles/{article_id}", response_model=ArticleResponse)
async def get_article(
    article_id: int,
    db: Session = Depends(get_db)
):
    """Get a specific article"""
    article = db.query(KnowledgeArticle).filter(KnowledgeArticle.id == article_id).first()
    if not article:
        raise HTTPException(status_code=404, detail="Article not found")
    
    # Increment views
    article.views += 1
    db.commit()
    
    return article


@router.get("/crop/{crop_name}")
async def get_crop_article(
    crop_name: str,
    lang: Optional[str] = None,
    refresh: bool = False,
    db: Session = Depends(get_db)
):
    """
    Get comprehensive crop information from Wikipedia API
    Fetches FULL article content (not just summary) and caches in database
    Uses user's language preference if available
    """
    from app.models.extended import UserPreference
    
    crop_lower = crop_name.lower()
    
    # Default to English if no language specified
    if not lang:
        lang = "en"
    
    # Check if article exists in database for this language and is recent (not older than 7 days)
    if not refresh:
        article = db.query(KnowledgeArticle).filter(
            KnowledgeArticle.category == "crop",
            KnowledgeArticle.tags.like(f"%{crop_lower}%"),
            KnowledgeArticle.tags.like(f"%{lang}%")
        ).order_by(KnowledgeArticle.created_at.desc()).first()
        
        if article and (datetime.utcnow() - article.created_at) < timedelta(days=7):
            # Increment views
            article.views += 1
            db.commit()
            return article
    
    # Fetch FULL article from Wikipedia (not just summary)
    try:
        wikipedia_data = get_crop_wikipedia_info(crop_name, lang=lang, full_content=True)
        
        if not wikipedia_data:
            raise HTTPException(status_code=404, detail=f"Information not found for {crop_name} in {lang}")
        
        # Format full content
        title = wikipedia_data.get("title", crop_name.title())
        # Use full content, not just extract
        full_content = wikipedia_data.get("content", "")
        if not full_content and wikipedia_data.get("extract"):
            full_content = f"# {title}\n\n{wikipedia_data.get('extract', '')}"
        
        # Add Wikipedia source link
        url = wikipedia_data.get("url", "")
        if url:
            full_content += f"\n\n---\n\n*Source: [Wikipedia - {title}]({url})*"
        
        # Create or update article in database
        article = db.query(KnowledgeArticle).filter(
            KnowledgeArticle.title == title,
            KnowledgeArticle.category == "crop",
            KnowledgeArticle.tags.like(f"%{lang}%")
        ).first()
        
        if article:
            # Update existing article with full content
            article.content = full_content
            article.tags = f"{crop_lower}, wikipedia, {lang}, full-article"
            article.created_at = datetime.utcnow()
        else:
            # Create new article with full content
            article = KnowledgeArticle(
                title=title,
                content=full_content,
                category="crop",
                tags=f"{crop_lower}, wikipedia, {lang}, full-article",
                author="Wikipedia",
                views=1,
                is_featured=True,
                created_at=datetime.utcnow()
            )
            db.add(article)
        
        db.commit()
        db.refresh(article)
        
        return article
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching Wikipedia data: {str(e)}")


@router.get("/search")
async def search_articles(
    query: str,
    lang: str = "en",
    limit: int = 10,
    db: Session = Depends(get_db)
):
    """
    Search for articles using Wikipedia search
    """
    try:
        # Search Wikipedia
        wikipedia_results = search_wikipedia(query, lang=lang, limit=limit)
        
        # Also search local database
        db_articles = db.query(KnowledgeArticle).filter(
            KnowledgeArticle.title.ilike(f"%{query}%")
        ).limit(limit).all()
        
        results = {
            "wikipedia_results": wikipedia_results,
            "local_articles": [
                {
                    "id": article.id,
                    "title": article.title,
                    "category": article.category,
                    "views": article.views
                }
                for article in db_articles
            ]
        }
        
        return results
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error searching: {str(e)}")


@router.get("/categories")
async def get_categories(db: Session = Depends(get_db)):
    """Get all article categories"""
    categories = db.query(KnowledgeArticle.category).distinct().all()
    return {"categories": [c[0] for c in categories if c[0]]}

