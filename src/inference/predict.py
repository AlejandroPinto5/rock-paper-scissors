
import os
from ultralytics import YOLO
import argparse

# Configuración rutas 
WEIGHTS_PATH = os.path.join("weights", "best.pt") 
DEFAULT_IMAGE = "/content/drive/MyDrive/YOLO/rock-paper-scissors-eval/data/test/images/egohands-public-1621349890675_png_jpg.rf.e49eff86b99277ec3c42170154f675de.jpg" 

def run_inference(image_path):
    # Cargar modelo entrenado
    if not os.path.exists(WEIGHTS_PATH):
        print(f"Error: Weights file not found at {WEIGHTS_PATH}.")
        return

    model = YOLO(WEIGHTS_PATH)
    print(f"Model loaded successfully from: {WEIGHTS_PATH}")

    # Ejecutar predicción
    results = model.predict(source=image_path, conf=0.4, verbose=True)

    # Imprimir resultados
    print("\n--- Inference Results ---")
    if not results or len(results[0].boxes) == 0:
        print("No objects detected above the 0.4 confidence threshold.")
        return

    for r in results:
        boxes = r.boxes
        print(f"Image processed: {r.path}")
        if len(boxes) > 0:
            print("Prediction Summary:")
            for box in boxes:
                cls_id = int(box.cls[0])
                label = model.names[cls_id]
                conf = float(box.conf[0])
                bbox = box.xyxy[0].tolist()
                print(f"  - Label: {label}, Confidence: {conf:.4f}, BBox: {[int(x) for x in bbox]}")
        else:
            print("No detections found for this image (filtered by confidence).")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run YOLOv8 inference on a single image.")
    parser.add_argument(
        '--image', 
        type=str, 
        default=DEFAULT_IMAGE, 
        help='Path to the input image file.'
    )
    args = parser.parse_args()
    
    if os.path.exists(args.image):
        run_inference(args.image)
    else:
        print(f"Error: Image not found at {args.image}. Check your data directory.")
