
# This script is saved as train.py in the src/train folder

from ultralytics import YOLO

# Load a pretrained model 
model = YOLO('yolov8s.pt') 

# Start training
results = model.train(
    data='data.yaml', 
    epochs=30, 
    imgsz=640, 
    name='rps_yolov8m_run',
    project='../../runs/detect' 
)
