"""
Automated Integration and Unit Test Suite for Plant Disease Detector
"""
import io
import sys
from pathlib import Path
from PIL import Image

# Ensure root directory is on Python path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from starlette.testclient import TestClient
from app.server import app

client = TestClient(app)

def test_home_page():
    response = client.get("/")
    assert response.status_code == 200
    assert "PLANT DISEASE DETECTOR" in response.text
    assert "analysis-form" in response.text

def test_static_assets():
    for asset in ["style.css", "client.js", "bgd.jpg", "img.jpg", "leaf.png"]:
        res = client.get(f"/static/{asset}")
        assert res.status_code == 200, f"Asset /static/{asset} failed"

def test_analyze_upload():
    # Create test leaf image in memory
    img = Image.new("RGB", (224, 224), color=(34, 139, 34))
    buf = io.BytesIO()
    img.save(buf, format="JPEG")
    buf.seek(0)
    
    response = client.post(
        "/analyze",
        files={"file": ("leaf.jpg", buf, "image/jpeg")}
    )
    assert response.status_code == 200
    data = response.json()
    assert "result" in data
    assert len(data["result"]) > 0
    print(f"Prediction result: {data['result']}")

if __name__ == "__main__":
    print("Running automated test suite...")
    test_home_page()
    print("[PASS] Home page passed")
    test_static_assets()
    print("[PASS] Static assets passed")
    test_analyze_upload()
    print("[PASS] /analyze upload prediction passed")
    print("\n=== ALL TESTS PASSED SUCCESSFULLY! ===")
