"""
Image-based Disease Detection endpoints
"""
import os
import base64
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
import io
try:
    from PIL import Image
    import numpy as np
    IMAGE_PROCESSING_AVAILABLE = True
except ImportError:
    IMAGE_PROCESSING_AVAILABLE = False
    # Fallback for basic image handling
    Image = None
    np = None
from app.db.database import get_db
from app.models.user import User
from app.models.extended import DiseaseDetection
from app.api.v1.endpoints.auth import get_current_user
from app.services.disease_detection_service import get_disease_service

router = APIRouter()

# Disease database for common crop diseases
CROP_DISEASES = {
    "rice": {
        "blast": {
            "name": "Rice Blast",
            "symptoms": "Diamond-shaped lesions on leaves, nodes, and panicles",
            "treatment": "Use resistant varieties, apply fungicides (Tricyclazole, Isoprothiolane)",
            "prevention": "Avoid excess nitrogen, maintain proper spacing, use certified seeds"
        },
        "bacterial_leaf_blight": {
            "name": "Bacterial Leaf Blight",
            "symptoms": "Water-soaked lesions turning yellow, wilting of leaves",
            "treatment": "Copper-based bactericides, remove infected plants",
            "prevention": "Use disease-free seeds, avoid water stress, proper drainage"
        },
        "sheath_blight": {
            "name": "Sheath Blight",
            "symptoms": "Oval or elliptical lesions on leaf sheaths",
            "treatment": "Fungicides (Validamycin, Propiconazole)",
            "prevention": "Proper spacing, avoid excess nitrogen, crop rotation"
        }
    },
    "wheat": {
        "rust": {
            "name": "Wheat Rust",
            "symptoms": "Orange-brown pustules on leaves and stems",
            "treatment": "Fungicides (Triazoles, Strobilurins)",
            "prevention": "Resistant varieties, early planting, crop rotation"
        },
        "karnal_bunt": {
            "name": "Karnal Bunt",
            "symptoms": "Partial bunting of grains, fishy odor",
            "treatment": "Seed treatment with fungicides",
            "prevention": "Use certified seeds, avoid late planting"
        }
    },
    "tomato": {
        "early_blight": {
            "name": "Early Blight",
            "symptoms": "Dark brown spots with concentric rings on leaves",
            "treatment": "Fungicides (Chlorothalonil, Mancozeb)",
            "prevention": "Proper spacing, avoid overhead irrigation, crop rotation"
        },
        "late_blight": {
            "name": "Late Blight",
            "symptoms": "Water-soaked lesions on leaves and fruits",
            "treatment": "Fungicides (Metalaxyl, Mancozeb)",
            "prevention": "Resistant varieties, proper spacing, avoid wet conditions"
        }
    },
    "potato": {
        "late_blight": {
            "name": "Late Blight",
            "symptoms": "Dark lesions on leaves and stems, white mold in humid conditions",
            "treatment": "Fungicides (Metalaxyl, Mancozeb)",
            "prevention": "Use certified seed tubers, proper spacing, avoid overhead irrigation"
        },
        "early_blight": {
            "name": "Early Blight",
            "symptoms": "Dark brown spots with target-like appearance",
            "treatment": "Fungicides (Chlorothalonil)",
            "prevention": "Crop rotation, proper nutrition, avoid stress"
        }
    },
    "maize": {
        "northern_leaf_blight": {
            "name": "Northern Leaf Blight",
            "symptoms": "Long, elliptical gray-green lesions",
            "treatment": "Fungicides (Propiconazole, Azoxystrobin)",
            "prevention": "Resistant hybrids, crop rotation, tillage"
        },
        "common_rust": {
            "name": "Common Rust",
            "symptoms": "Small, round to elongated pustules on leaves",
            "treatment": "Fungicides if severe",
            "prevention": "Resistant hybrids, early planting"
        }
    }
}


class DiseaseDetectionResponse(BaseModel):
    id: int
    crop_name: str
    detected_disease: Optional[str]
    confidence: Optional[float]
    severity: Optional[str]
    recommendations: Optional[str]
    image_url: str
    detected_at: datetime
    
    class Config:
        from_attributes = True


def detect_disease_from_image(image, crop_name: str) -> dict:
    """
    Detect disease from crop image using ML model
    Uses trained deep learning model for accurate detection
    """
    # Convert to RGB if needed
    if image.mode != 'RGB':
        image = image.convert('RGB')
    
    # Use ML-based disease detection service
    disease_service = get_disease_service()
    detection_result = disease_service.predict_disease(image, crop_name)
    
    return detection_result


@router.post("/detect", response_model=DiseaseDetectionResponse)
async def detect_disease(
    crop_name: str,
    field_id: Optional[int] = None,
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Upload an image and detect crop diseases
    """
    # Validate file type
    if not file.content_type or not file.content_type.startswith('image/'):
        raise HTTPException(status_code=400, detail="File must be an image")
    
    if not IMAGE_PROCESSING_AVAILABLE:
        raise HTTPException(status_code=500, detail="Image processing libraries not available. Please install Pillow and numpy.")
    
    try:
        # Read image
        contents = await file.read()
        image = Image.open(io.BytesIO(contents))
        
        # Validate image size (max 10MB)
        if len(contents) > 10 * 1024 * 1024:
            raise HTTPException(status_code=400, detail="Image size must be less than 10MB")
        
        # Save image to uploads directory
        upload_dir = "uploads/disease_detection"
        os.makedirs(upload_dir, exist_ok=True)
        
        filename = f"{current_user.id}_{datetime.utcnow().timestamp()}_{file.filename}"
        filepath = os.path.join(upload_dir, filename)
        
        # Save image
        image.save(filepath, format='JPEG', quality=85)
        image_url = f"/uploads/disease_detection/{filename}"
        
        # Detect disease
        detection_result = detect_disease_from_image(image, crop_name)
        
        # Create comprehensive recommendations
        recommendations = ""
        if detection_result["disease"]:
            # Format treatment and prevention as lists
            treatment_text = ""
            if isinstance(detection_result.get("treatment"), list):
                treatment_text = "\n".join([f"- {item}" for item in detection_result["treatment"]])
            else:
                treatment_text = detection_result.get("treatment", "")
            
            prevention_text = ""
            if isinstance(detection_result.get("prevention"), list):
                prevention_text = "\n".join([f"- {item}" for item in detection_result["prevention"]])
            else:
                prevention_text = detection_result.get("prevention", "")
            
            # Add severity indicators if available
            severity_info = ""
            if detection_result.get("severity_indicators"):
                indicators = detection_result["severity_indicators"]
                current_severity = detection_result.get("severity", "moderate")
                if current_severity in indicators:
                    severity_info = f"\n\n**Severity Indicators ({current_severity}):**\n{indicators[current_severity]}"
            
            recommendations = f"""
**Detected Disease:** {detection_result["disease"]}
**Confidence:** {detection_result["confidence"]*100:.1f}%
**Severity:** {detection_result["severity"].title() if detection_result.get("severity") else "Unknown"}

**Symptoms:**
{detection_result.get("symptoms", "Symptoms not available")}

**Treatment:**
{treatment_text}

**Prevention:**
{prevention_text}
{severity_info}
"""
        
        # Save detection record
        db_detection = DiseaseDetection(
            user_id=current_user.id,
            field_id=field_id,
            crop_name=crop_name,
            image_url=image_url,
            detected_disease=detection_result["disease"],
            confidence=detection_result["confidence"],
            severity=detection_result["severity"],
            recommendations=recommendations,
            detected_at=datetime.utcnow()
        )
        db.add(db_detection)
        db.commit()
        db.refresh(db_detection)
        
        return db_detection
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing image: {str(e)}")


@router.get("/history", response_model=List[DiseaseDetectionResponse])
async def get_detection_history(
    crop_name: Optional[str] = None,
    field_id: Optional[int] = None,
    limit: int = 20,
    skip: int = 0,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get disease detection history for the current user"""
    query = db.query(DiseaseDetection).filter(DiseaseDetection.user_id == current_user.id)
    
    if crop_name:
        query = query.filter(DiseaseDetection.crop_name == crop_name)
    if field_id:
        query = query.filter(DiseaseDetection.field_id == field_id)
    
    detections = query.order_by(DiseaseDetection.detected_at.desc()).offset(skip).limit(limit).all()
    return detections


@router.get("/{detection_id}", response_model=DiseaseDetectionResponse)
async def get_detection(
    detection_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get a specific disease detection record"""
    detection = db.query(DiseaseDetection).filter(
        DiseaseDetection.id == detection_id,
        DiseaseDetection.user_id == current_user.id
    ).first()
    
    if not detection:
        raise HTTPException(status_code=404, detail="Detection record not found")
    
    return detection


@router.delete("/{detection_id}")
async def delete_detection(
    detection_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Delete a disease detection record"""
    detection = db.query(DiseaseDetection).filter(
        DiseaseDetection.id == detection_id,
        DiseaseDetection.user_id == current_user.id
    ).first()
    
    if not detection:
        raise HTTPException(status_code=404, detail="Detection record not found")
    
    # Delete image file if exists
    if detection.image_url and os.path.exists(detection.image_url.lstrip('/')):
        try:
            os.remove(detection.image_url.lstrip('/'))
        except:
            pass
    
    db.delete(detection)
    db.commit()
    
    return {"message": "Detection record deleted successfully"}

