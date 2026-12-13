import os
import sys
import io
import time
from pathlib import Path
from PIL import Image

import uvicorn
from starlette.applications import Starlette
from starlette.middleware.cors import CORSMiddleware
from starlette.responses import HTMLResponse, JSONResponse
from starlette.staticfiles import StaticFiles

# Add project root to sys.path
BASE_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = BASE_DIR.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from app.model import PlantDiseaseClassifier

# Mapping from modern classifier label to exact original fastai class name
LABEL_TO_ORIGINAL = {
    "Apple Scab": "Apple___Apple_scab",
    "Apple with Black Rot": "Apple___Black_rot",
    "Cedar Apple Rust": "Apple___Cedar_apple_rust",
    "Healthy Apple": "Apple___healthy",
    "Healthy Blueberry Plant": "Blueberry___healthy",
    "Cherry with Powdery Mildew": "Cherry_(including_sour)___Powdery_mildew",
    "Healthy Cherry Plant": "Cherry_(including_sour)___healthy",
    "Corn (Maize) with Cercospora and Gray Leaf Spot": "Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot",
    "Corn (Maize) with Common Rust": "Corn_(maize)___Common_rust_",
    "Corn (Maize) with Northern Leaf Blight": "Corn_(maize)___Northern_Leaf_Blight",
    "Healthy Corn (Maize) Plant": "Corn_(maize)___healthy",
    "Grape with Black Rot": "Grape___Black_rot",
    "Grape with Esca (Black Measles)": "Grape___Esca_(Black_Measles)",
    "Grape with Isariopsis Leaf Spot": "Grape___Leaf_blight_(Isariopsis_Leaf_Spot)",
    "Grape___healthy": "Grape___healthy",
    "Orange with Citrus Greening": "Orange___Haunglongbing_(Citrus_greening)",
    "Peach with Bacterial Spot": "Peach___Bacterial_spot",
    "Healthy Peach Plant": "Peach___healthy",
    "Bell Pepper with Bacterial Spot": "Pepper,_bell___Bacterial_spot",
    "Healthy Bell Pepper Plant": "Pepper,_bell___healthy",
    "Potato with Early Blight": "Potato___Early_blight",
    "Potato with Late Blight": "Potato___Late_blight",
    "Healthy Potato Plant": "Potato___healthy",
    "Healthy Raspberry Plant": "Raspberry___healthy",
    "Healthy Soybean Plant": "Soybean___healthy",
    "Squash with Powdery Mildew": "Squash___Powdery_mildew",
    "Strawberry with Leaf Scorch": "Strawberry___Leaf_scorch",
    "Healthy Strawberry Plant": "Strawberry___healthy",
    "Tomato with Bacterial Spot": "Tomato___Bacterial_spot",
    "Tomato with Early Blight": "Tomato___Early_blight",
    "Tomato with Late Blight": "Tomato___Late_blight",
    "Tomato with Leaf Mold": "Tomato___Leaf_Mold",
    "Tomato with Septoria Leaf Spot": "Tomato___Septoria_leaf_spot",
    "Tomato with Spider Mites or Two-spotted Spider Mite": "Tomato___Spider_mites Two-spotted_spider_mite",
    "Tomato with Target Spot": "Tomato___Target_Spot",
    "Tomato Yellow Leaf Curl Virus": "Tomato___Tomato_Yellow_Leaf_Curl_Virus",
    "Tomato Mosaic Virus": "Tomato___Tomato_mosaic_virus",
    "Healthy Tomato Plant": "Tomato___healthy"
}

app = Starlette()
app.add_middleware(CORSMiddleware, allow_origins=['*'], allow_headers=['X-Requested-With', 'Content-Type'])

# Mount static files directory
static_dir = BASE_DIR / "static"
app.mount('/static', StaticFiles(directory=str(static_dir)), name='static')

# Initialize model
print("Loading model...")
classifier = PlantDiseaseClassifier.get_instance()
print("Model ready!")


@app.route('/')
async def homepage(request):
    index_file = BASE_DIR / 'view' / 'index.html'
    return HTMLResponse(index_file.open(encoding="utf-8").read())


@app.route('/analyze', methods=['POST'])
async def analyze(request):
    form = await request.form()
    if 'file' not in form:
        return JSONResponse({'error': 'No file uploaded'}, status_code=400)
        
    img_bytes = await form['file'].read()
    try:
        img = Image.open(io.BytesIO(img_bytes)).convert("RGB")
    except Exception as e:
        return JSONResponse({'error': f'Invalid image: {str(e)}'}, status_code=400)

    # Run PyTorch MobileNetV2 prediction
    pred_data = classifier.predict(img)
    top_label = pred_data["prediction"]["label"]
    confidence_percent = pred_data["prediction"]["confidence_percent"]

    # Match original repository format (e.g. 'Tomato___Early_blight')
    original_code = LABEL_TO_ORIGINAL.get(top_label, top_label.replace(" ", "_"))
    
    # Include original class code and confidence percentage
    result_text = f"{original_code} (Confidence: {confidence_percent}%)"

    return JSONResponse({
        'result': result_text,
        'label': top_label,
        'confidence': f"{confidence_percent}%",
        'latency_ms': pred_data["inference_time_ms"]
    })


if __name__ == '__main__':
    port = 8080
    host = '0.0.0.0'
    for i, arg in enumerate(sys.argv):
        if arg == '--port' and i + 1 < len(sys.argv):
            port = int(sys.argv[i + 1])
        elif arg == '--host' and i + 1 < len(sys.argv):
            host = sys.argv[i + 1]

    if 'serve' in sys.argv or True:
        print("=" * 60)
        print("Plant Disease Detector Server")
        print(f"Running at: http://localhost:{port}/")
        print("=" * 60)
        uvicorn.run(app=app, host=host, port=port, log_level="info")
