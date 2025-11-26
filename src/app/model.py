
import os
import io
from typing import Dict
from PIL import Image
from ultralytics import YOLO
import numpy as np

# setting
CONFIDENCE_THRESHOLD = 0.4
WEIGHTS_PATH = os.path.join("..", "..", "weights", "best.pt") 

class YOLOv8Inference:
    #Clase para cargar el modelo YOLOv8 y realizar inferencia
    
    def __init__(self):
        self.model = None
        self.class_names = ['paper', 'rock', 'scissors']
        self.load_model()

    def load_model(self):
        #Carga el modelo de pesos entrenados
        if not os.path.exists(WEIGHTS_PATH):
            print(f"Error: Weights file not found at {WEIGHTS_PATH}")
            return
            
        print(f"Loading model from: {WEIGHTS_PATH}")
        self.model = YOLO(WEIGHTS_PATH)

    def predict(self, image_data: bytes) -> Dict[str, any]:
        # Realiza la inferencia en una imagen y devuelve la detección con mayor confianza.
        
        if self.model is None:
            return {
                "prediction": "undecided", 
                "confidence": 0.0, 
                "bbox": [0,0,0,0],
                "reason": "Model not loaded"
            }

        #Cargar imagen
        image = Image.open(io.BytesIO(image_data))
        
        # Ejecutar predicción
        results = self.model.predict(
            source=image, 
            conf=CONFIDENCE_THRESHOLD,
            verbose=False
        )
        
        #Procesar los resultados 
        best_prediction = {
            "prediction": "undecided", 
            "confidence": 0.0, 
            "bbox": [0,0,0,0],
            "reason": f"Confidence below {CONFIDENCE_THRESHOLD}"
        }
        
        if not results or len(results[0].boxes) == 0:
            return best_prediction

        # Analizar todas las detecciones para encontrar la de mayor confianza
        max_conf = 0.0
        best_box = None
        
        for box in results[0].boxes:
            conf = float(box.conf[0])
            cls_id = int(box.cls[0])
            label = self.class_names[cls_id]
            
            if conf > max_conf:
                max_conf = conf
                best_box = box
                best_prediction = {
                    "prediction": label,
                    "confidence": round(conf, 4),
                    "bbox": best_box.xyxy[0].tolist() 
                }

        return best_prediction

# Inicializa modelo
yolo_model = YOLOv8Inference()
