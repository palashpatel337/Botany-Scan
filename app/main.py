import os
import io
import time
import base64
import logging
from typing import Optional, List, Dict, Any
from pathlib import Path
from PIL import Image

from fastapi import FastAPI, File, UploadFile, HTTPException, Body
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, JSONResponse, FileResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from app.model import PlantDiseaseClassifier
from app.disease_info import DISEASE_DATABASE, get_disease_info

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s: %(message)s")
logger = logging.getLogger(__name__)

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"
SAMPLES_DIR = STATIC_DIR / "samples"

app = FastAPI(
    title="Plant Disease Detector API",
    description="Next-generation AI Plant Disease Identification & Treatment Recommendation API powered by PyTorch & MobileNetV2",
    version="2.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global model instance
classifier: Optional[PlantDiseaseClassifier] = None
startup_time = time.time()


@app.on_event("startup")
async def startup_event():
    global classifier
    logger.info("Initializing Plant Disease Classifier on startup...")
    classifier = PlantDiseaseClassifier.get_instance()
    logger.info("Classifier successfully initialized and ready for requests.")


# Mount static directory
app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")


class Base64PredictRequest(BaseModel):
    image_base64: Optional[str] = None
    sample_name: Optional[str] = None


@app.get("/", response_class=HTMLResponse)
async def serve_index():
    index_file = STATIC_DIR / "index.html"
    if index_file.exists():
        return HTMLResponse(content=index_file.read_text(encoding="utf-8"))
    return HTMLResponse("<h1>Plant Disease Detector API is running. index.html not found.</h1>")


@app.get("/api/health")
async def health_check():
    return {
        "status": "online",
        "uptime_seconds": round(time.time() - startup_time, 2),
        "model_loaded": classifier is not None,
        "classes_count": len(classifier.id2label) if classifier else 38,
        "device": str(classifier.device) if classifier else "cpu"
    }


@app.get("/api/samples")
async def list_sample_images():
    """Returns available sample leaf images for instant demonstration."""
    samples = [
        {
            "id": "tomato_early_blight",
            "filename": "tomato_early_blight.png",
            "url": "/static/samples/tomato_early_blight.png",
            "title": "Tomato Early Blight",
            "crop": "Tomato",
            "description": "Leaf displaying classic dark concentric target rings and yellow halo."
        },
        {
            "id": "pepper_bacterial_spot",
            "filename": "pepper_bacterial_spot.png",
            "url": "/static/samples/pepper_bacterial_spot.png",
            "title": "Bell Pepper Bacterial Spot",
            "crop": "Bell Pepper",
            "description": "Leaf showing small dark water-soaked lesions."
        },
        {
            "id": "pepper_healthy",
            "filename": "pepper_healthy.png",
            "url": "/static/samples/pepper_healthy.png",
            "title": "Healthy Bell Pepper",
            "crop": "Bell Pepper",
            "description": "Pristine, deep green bell pepper foliage with no signs of disease."
        }
    ]
    return {"samples": samples}


@app.get("/api/crops")
async def list_crops():
    """Returns list of distinct crops covered by the detector."""
    crops = sorted(list({info["crop"] for info in DISEASE_DATABASE.values()}))
    return {"crops": crops, "total": len(crops)}


@app.get("/api/diseases")
async def list_diseases(crop: Optional[str] = None):
    """Returns encyclopedia information for all diseases or filtered by crop."""
    results = []
    for label, info in DISEASE_DATABASE.items():
        if crop and info["crop"].lower() != crop.lower():
            continue
        item = dict(info)
        item["label"] = label
        results.append(item)
    return {"total": len(results), "diseases": results}


def process_image(image_bytes: bytes) -> Dict[str, Any]:
    global classifier
    if classifier is None:
        classifier = PlantDiseaseClassifier.get_instance()
    try:
        image = Image.open(io.BytesIO(image_bytes)).convert("RGB")
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Invalid image format: {str(e)}")
    
    return classifier.predict(image, top_k=5)


@app.post("/api/predict")
async def predict_file(file: UploadFile = File(...)):
    """Predict disease from multipart uploaded image file."""
    if not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="Uploaded file must be an image (JPEG, PNG, WEBP).")
    
    contents = await file.read()
    if len(contents) == 0:
        raise HTTPException(status_code=400, detail="Uploaded file is empty.")
    if len(contents) > 20 * 1024 * 1024:
        raise HTTPException(status_code=400, detail="File too large (max 20 MB).")
        
    return process_image(contents)


@app.post("/api/predict-json")
async def predict_base64_or_sample(payload: Base64PredictRequest):
    """Predict disease from base64 string (webcam) or pre-loaded sample filename."""
    if payload.sample_name:
        sample_path = SAMPLES_DIR / payload.sample_name
        if not sample_path.exists():
            raise HTTPException(status_code=404, detail=f"Sample '{payload.sample_name}' not found.")
        contents = sample_path.read_bytes()
        return process_image(contents)

    if payload.image_base64:
        data = payload.image_base64
        if "," in data:
            data = data.split(",", 1)[1]
        try:
            image_bytes = base64.b64decode(data)
            return process_image(image_bytes)
        except Exception as e:
            raise HTTPException(status_code=400, detail=f"Malformed base64 image data: {str(e)}")

    raise HTTPException(status_code=400, detail="Either 'image_base64' or 'sample_name' must be provided.")
