# 🌿 Plant Disease Detector & Treatment Advisor

[![Python 3.14+](https://img.shields.io/badge/python-3.14+-blue.svg)](https://www.python.org/downloads/)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.10-ee4c2c.svg)](https://pytorch.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.135-009688.svg)](https://fastapi.tiangolo.com)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

An intelligent AI-powered agricultural diagnosis platform that detects plant leaf diseases across **38 crop conditions** and provides actionable agronomic advice, including:
- **Observed symptoms and pathogen profiles**
- **Organic and biological treatments** (neem oil, copper soap, beneficial microbes)
- **Targeted chemical fungicides/bactericides**
- **Long-term prevention and cultural management practices**

---

## 📸 Key Features

- **Blazing Fast CPU/GPU Inference**: Powered by MobileNetV2 (~50ms latency on CPU).
- **Interactive Web Interface**: Drag-and-drop leaf image upload, live camera/webcam snapshot support, and real-time probability charts.
- **1-Click Pre-Loaded Samples**: Test instantly without uploading images (Tomato Early Blight, Bell Pepper Bacterial Spot, Healthy Pepper).
- **Printable Diagnosis Reports**: Export clean PDF/Print reports directly from the browser for field use.
- **Disease Encyclopedia**: Interactive searchable database of all 38 diseases with filterable crop categories.
- **RESTful API**: Standardized JSON API with automated interactive Swagger docs (`/docs`).
- **Python 3.14 Compatible**: Modernized stack replacing legacy unmaintained dependencies with native PyTorch + FastAPI.

---

## 🚀 Quick Start

### 1. Prerequisites & Virtual Environment
Ensure you have Python 3.10+ (or Python 3.14) installed.

```bash
# Clone the repository
git clone https://github.com/imskr/Plant_Disease_Detection.git
cd Plant_Disease_Detection

# Create and activate virtual environment
python -m venv venv

# On Windows:
venv\Scripts\activate
# On Linux/macOS:
source venv/bin/activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Launch the Application

You can launch using either command:

```bash
# Using the root launcher
python run.py

# Or using the legacy command
python app/server.py serve
```

Open your browser and navigate to:
**👉 http://localhost:8080/**

Interactive API documentation is available at:
**👉 http://localhost:8080/docs**

---

## 🌐 REST API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/` | Web application UI |
| `POST` | `/api/predict` | Multipart file upload image prediction |
| `POST` | `/api/predict-json` | Base64 webcam image or sample name prediction |
| `GET` | `/api/samples` | List of pre-loaded sample leaf images |
| `GET` | `/api/diseases` | Full encyclopedia of 38 diseases (optional `?crop=Tomato`) |
| `GET` | `/api/crops` | List of supported crop names |
| `GET` | `/api/health` | Service health status, device info, and uptime |

### Example cURL Request:
```bash
curl -X POST "http://localhost:8080/api/predict" \
  -H "accept: application/json" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@sample_leaf.jpg"
```

---

## 📊 Supported Crops & Diseases (38 Classes)

| Crop | Classes & Conditions |
| :--- | :--- |
| **Apple** | Apple Scab, Black Rot, Cedar Apple Rust, Healthy |
| **Blueberry** | Healthy Blueberry |
| **Cherry** | Powdery Mildew, Healthy Cherry |
| **Corn (Maize)** | Cercospora / Gray Leaf Spot, Common Rust, Northern Leaf Blight, Healthy Corn |
| **Grape** | Black Rot, Esca (Black Measles), Isariopsis Leaf Spot, Healthy Grape |
| **Orange** | Citrus Greening (Huanglongbing) |
| **Peach** | Bacterial Spot, Healthy Peach |
| **Bell Pepper** | Bacterial Spot, Healthy Bell Pepper |
| **Potato** | Early Blight, Late Blight, Healthy Potato |
| **Raspberry** | Healthy Raspberry |
| **Soybean** | Healthy Soybean |
| **Squash** | Powdery Mildew |
| **Strawberry** | Leaf Scorch, Healthy Strawberry |
| **Tomato** | Bacterial Spot, Early Blight, Late Blight, Leaf Mold, Septoria Leaf Spot, Spider Mites, Target Spot, Yellow Leaf Curl Virus, Mosaic Virus, Healthy Tomato |

---

## 🐳 Docker Deployment

Build and run using Docker:

```bash
# Build the Docker image
docker build -t plant-disease-detector .

# Run the container
docker run --rm -it -p 8080:8080 plant-disease-detector
```

Visit `http://localhost:8080` in your browser.

---

## 📜 Citation & Credits

- Original creator: **[Shubham Kumar](https://github.com/imskr)**
- Dataset: [PlantVillage Paper](https://arxiv.org/abs/1511.08060) (*Mohanty et al., 2016*)
