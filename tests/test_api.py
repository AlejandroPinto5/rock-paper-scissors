
@pytest.mark.asyncio
async def test_api_status():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        response = await ac.get("/")
    assert response.status_code == 404 

@pytest.mark.asyncio
async def test_play_endpoint_success():
    files = {
        "player_a": ("rock.jpg", b"fake image data A", "image/jpeg"),
        "player_b": ("scissors.jpg", b"fake image data B", "image/jpeg"),
    }

    async with AsyncClient(app=app, base_url="http://test") as ac:
        response = await ac.post("/play", files=files)
    
    assert response.status_code == 200
    data = response.json()
    
    # Se deben verificar los campos clave
    assert "player_a" in data
    assert "winner" in data
    assert data["winner"] in ["player_a", "player_b", "tie", "undecided"]
    
    # Verificación de la estructura de la predicción
    assert "prediction" in data["player_a"]
    assert "confidence" in data["player_a"]
    assert "bbox" in data["player_a"]

