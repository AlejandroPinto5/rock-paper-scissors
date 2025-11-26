#  Rock–Paper–Scissors Detector (YOLOv8 + FastAPI)

Este repositorio contiene una solución completa para la tarea de detección de gestos **Piedra**, **Papel** y **Tijera** utilizando **YOLOv8**, acompañada de una API REST desarrollada con **FastAPI** y un entorno completamente dockerizado para su ejecución reproducible.

---

## Descripción general

El sistema permite:

- Entrenar un detector YOLOv8 para clasificar gestos de manos.
- Exponer un endpoint `/play` que recibe dos imágenes (jugador A y jugador B).
- Realizar inferencia sobre ambas imágenes.
- Determinar el ganador del enfrentamiento según las reglas del juego.
- Ejecutarse localmente o mediante Docker de forma reproducible.

## Objetivo del sistema

El endpoint `/play`:

1. Recibe dos imágenes vía `multipart/form-data`.
2. Realiza inferencia YOLOv8 sobre cada imagen.
3. Escoge la detección con mayor confianza.
4. Aplica un umbral para clasificar o devolver `undecided`.
5. Determina quién gana:
   - Piedra vence a Tijera
   - Tijera vence a Papel
   - Papel vence a Piedra
6. Responde en JSON con predicciones, confianza y ganador.

Ejemplo:

```json
{
  "player_a": {"prediction": "Piedra", "confidence": 0.92},
  "player_b": {"prediction": "Tijera", "confidence": 0.88},
  "winner": "player_a",
  "reason": "Piedra vence a Tijera"
}
---



