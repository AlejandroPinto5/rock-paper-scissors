
from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel
from typing import Dict, Any
from .model import yolo_model
from .utils import determine_winner

app = FastAPI(
    title="Rock Paper Scissors Detector API",
    description="API for detecting Rock, Paper, Scissors gestures and determining the winner.",
    version="1.0.0"
)


class PredictionDetail(BaseModel):
    prediction: str
    confidence: float
    bbox: list[float]

class GameResult(BaseModel):
    player_a: PredictionDetail
    player_b: PredictionDetail
    winner: str
    reason: str

@app.post("/play", response_model=GameResult)
async def play(
    player_a: UploadFile = File(..., description="Image file for Player A"),
    player_b: UploadFile = File(..., description="Image file for Player B"),
) -> Dict[str, Any]:
    
    if yolo_model.model is None:
        raise HTTPException(status_code=503, detail="Model not loaded. Check weights file path.")

    #Leer imágenes
    try:
        image_a_data = await player_a.read()
        image_b_data = await player_b.read()
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error reading image files: {e}")

    # Inferir predicciones
    pred_a = yolo_model.predict(image_a_data)
    pred_b = yolo_model.predict(image_b_data)

    #Determinar el ganador
    winner, reason = determine_winner(pred_a, pred_b)

    #Construir respuesta
    response = {
        "player_a": pred_a,
        "player_b": pred_b,
        "winner": winner,
        "reason": reason,
    }

    return response

