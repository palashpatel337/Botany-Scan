import os
import time
import logging

os.environ["HF_HUB_DISABLE_SYMLINKS_WARNING"] = "1"
os.environ["TRANSFORMERS_NO_ADVISORY_WARNINGS"] = "1"
from typing import Dict, Any, List
from PIL import Image
import torch
from transformers import AutoImageProcessor, AutoModelForImageClassification

from app.disease_info import get_disease_info

logger = logging.getLogger(__name__)

MODEL_ID = "neghani/plantvillage-mobilenetv2"

class PlantDiseaseClassifier:
    _instance = None

    def __init__(self):
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        logger.info(f"Loading Plant Disease Classifier on device: {self.device}")
        
        self.processor = AutoImageProcessor.from_pretrained(MODEL_ID)
        self.model = AutoModelForImageClassification.from_pretrained(MODEL_ID)
        self.model.to(self.device)
        self.model.eval()
        
        self.id2label = self.model.config.id2label
        logger.info(f"Model loaded successfully with {len(self.id2label)} classes.")

    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance

    def predict(self, image: Image.Image, top_k: int = 5) -> Dict[str, Any]:
        """
        Run inference on a PIL Image and return structured diagnostic details.
        """
        start_time = time.perf_counter()
        
        # Ensure RGB format
        if image.mode != "RGB":
            image = image.convert("RGB")
            
        inputs = self.processor(image, return_tensors="pt")
        inputs = {k: v.to(self.device) for k, v in inputs.items()}
        
        with torch.no_grad():
            outputs = self.model(**inputs)
            logits = outputs.logits
            probabilities = torch.softmax(logits, dim=-1)[0]
            
        k = min(top_k, len(self.id2label))
        top_probs, top_indices = torch.topk(probabilities, k=k)
        
        candidates: List[Dict[str, Any]] = []
        for prob, idx in zip(top_probs, top_indices):
            label = self.id2label[idx.item()]
            confidence = float(prob.item())
            info = get_disease_info(label)
            candidates.append({
                "label": label,
                "confidence": confidence,
                "confidence_percent": round(confidence * 100, 2),
                "crop": info.get("crop", "Unknown"),
                "condition": info.get("condition", label),
                "is_healthy": info.get("is_healthy", False),
                "severity": info.get("severity", "Moderate")
            })
            
        top_one = candidates[0]
        full_info = get_disease_info(top_one["label"])
        
        inference_time_ms = round((time.perf_counter() - start_time) * 1000, 2)
        
        return {
            "success": True,
            "prediction": {
                "label": top_one["label"],
                "confidence": top_one["confidence"],
                "confidence_percent": top_one["confidence_percent"],
                "crop": full_info["crop"],
                "condition": full_info["condition"],
                "is_healthy": full_info["is_healthy"],
                "severity": full_info["severity"],
                "pathogen": full_info.get("pathogen", "N/A"),
                "description": full_info["description"],
                "symptoms": full_info["symptoms"],
                "organic_remedies": full_info["organic_remedies"],
                "chemical_treatments": full_info["chemical_treatments"],
                "prevention": full_info["prevention"]
            },
            "top_candidates": candidates,
            "inference_time_ms": inference_time_ms,
            "model_info": {
                "name": "MobileNetV2 (PlantVillage 38 Classes)",
                "device": str(self.device),
                "classes_count": len(self.id2label)
            }
        }
