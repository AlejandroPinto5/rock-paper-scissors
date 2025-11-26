
from typing import Dict, Optional, Tuple

RULES = {
    "rock": "scissors",
    "scissors": "paper",
    "paper": "rock",
}

def determine_winner(
    pred_a: Dict[str, any], 
    pred_b: Dict[str, any]
) -> Tuple[str, str]:
    #Determina ganador basado en predicciones
    
    label_a = pred_a.get("prediction", "undecided").lower()
    label_b = pred_b.get("prediction", "undecided").lower()

    #Caso Indeciso 
    if label_a == "undecided" or label_b == "undecided":
        winner = "undecided"
        reason = "One or both players were undecided due to low confidence."
        return winner, reason

    #Caso Empate
    if label_a == label_b:
        return "tie", f"{label_a.capitalize()} vs {label_b.capitalize()} results in a tie."

    #Determinación del Ganador
    if RULES.get(label_a) == label_b:
        # Player A gana si la regla de juego lo permite
        winner = "player_a"
        reason = f"{label_a.capitalize()} beats {label_b.capitalize()}."
    else:
        # Player B gana
        winner = "player_b"
        reason = f"{label_b.capitalize()} beats {label_a.capitalize()}."
        
    return winner, reason
