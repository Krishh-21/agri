"""
Populate Forum with sample posts
"""
from app.db.database import SessionLocal
from app.models.extended import ForumPost, ForumComment
from app.models.user import User
from datetime import datetime, timedelta
import random

def populate_forum():
    """Add sample forum posts"""
    db = SessionLocal()
    
    # Get first user or create a demo user
    user = db.query(User).first()
    if not user:
        print("No users found. Please create a user first.")
        db.close()
        return
    
    posts_data = [
        {
            "title": "Best time to plant rice in Maharashtra?",
            "content": "I'm planning to plant rice this season. What's the best time to start planting in Maharashtra? I have a 2-acre field with good water availability. Any suggestions on varieties that work well in this region?",
            "category": "crop",
            "region": "Maharashtra",
            "crop_name": "Rice",
            "is_pinned": True
        },
        {
            "title": "Organic pest control for cotton",
            "content": "Has anyone tried organic methods to control pests in cotton? I'm trying to reduce chemical usage. Neem oil seems to work but I'm looking for more options. Share your experiences!",
            "category": "pest",
            "region": "Gujarat",
            "crop_name": "Cotton",
            "is_pinned": False
        },
        {
            "title": "Drip irrigation cost and benefits",
            "content": "I'm considering installing drip irrigation. Can anyone share their experience with costs and water savings? Is it worth the investment for a 5-acre farm?",
            "category": "general",
            "region": "Karnataka",
            "crop_name": None,
            "is_pinned": False
        },
        {
            "title": "Wheat yield improvement tips",
            "content": "My wheat yield has been decreasing over the past 2 years. Currently getting around 3 tons per hectare. What can I do to improve? Soil test shows normal NPK levels.",
            "category": "crop",
            "region": "Punjab",
            "crop_name": "Wheat",
            "is_pinned": False
        },
        {
            "title": "Government subsidy information",
            "content": "Does anyone know about the latest government subsidies for farmers? I heard there are new schemes for organic farming and drip irrigation. Where can I apply?",
            "category": "general",
            "region": "All",
            "crop_name": None,
            "is_pinned": False
        },
        {
            "title": "Sugarcane farming in UP",
            "content": "Planning to start sugarcane farming in Uttar Pradesh. Need advice on soil preparation, varieties, and expected returns. Any experienced farmers here?",
            "category": "crop",
            "region": "Uttar Pradesh",
            "crop_name": "Sugarcane",
            "is_pinned": False
        }
    ]
    
    try:
        created_posts = []
        for post_data in posts_data:
            # Check if post already exists
            existing = db.query(ForumPost).filter(
                ForumPost.title == post_data["title"]
            ).first()
            
            if not existing:
                post = ForumPost(
                    user_id=user.id,
                    **post_data,
                    upvotes=random.randint(2, 15),
                    views=random.randint(10, 100)
                )
                db.add(post)
                db.flush()  # Get the ID
                created_posts.append(post)
        
        db.commit()
        
        # Add some comments to posts
        for post in created_posts[:3]:  # Add comments to first 3 posts
            comments_data = [
                {
                    "content": "Great question! In Maharashtra, the best time is usually June-July for Kharif season. Make sure you have adequate water supply.",
                    "upvotes": random.randint(1, 5)
                },
                {
                    "content": "I've been farming rice for 10 years. I recommend using certified seeds and proper water management. You can expect 4-5 tons per hectare with good practices.",
                    "upvotes": random.randint(2, 8)
                }
            ]
            
            for comment_data in comments_data:
                comment = ForumComment(
                    post_id=post.id,
                    user_id=user.id,
                    content=comment_data["content"],
                    upvotes=comment_data["upvotes"]
                )
                db.add(comment)
        
        db.commit()
        print(f"✅ Added {len(created_posts)} forum posts with comments!")
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    populate_forum()

