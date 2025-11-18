from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
import uvicorn

app = FastAPI(title="Players API in Python")

# Modelo de datos
class Player(BaseModel):
    id: int
    name: str
    number: int

# "Base de datos" en memoria (solo para practicar)
players_db: List[Player] = [
    Player(id=1, name="Messi", number=10),
    Player(id=2, name="Cristiano", number=7),
]


@app.get("/")
def root():
    return {"status": "ok", "message": "API FastAPI en Docker funcionando"}


@app.get("/api/players", response_model=List[Player])
def get_players():
    return players_db


@app.get("/api/players/{player_id}", response_model=Player)
def get_player(player_id: int):
    for p in players_db:
        if p.id == player_id:
            return p
    raise HTTPException(status_code=404, detail="Player not found")


@app.post("/api/players", response_model=Player)
def create_player(player: Player):
    # Validación simple para evitar IDs repetidos
    for p in players_db:
        if p.id == player.id:
            raise HTTPException(status_code=400, detail="ID already exists")
    players_db.append(player)
    return player


@app.put("/api/players/{player_id}", response_model=Player)
def update_player(player_id: int, player: Player):
    for idx, p in enumerate(players_db):
        if p.id == player_id:
            players_db[idx] = player
            return player
    raise HTTPException(status_code=404, detail="Player not found")


@app.delete("/api/players/{player_id}")
def delete_player(player_id: int):
    for idx, p in enumerate(players_db):
        if p.id == player_id:
            players_db.pop(idx)
            return {"message": "Player deleted"}
    raise HTTPException(status_code=404, detail="Player not found")



# Solo para ejecutar localmente (no en Docker)
if __name__ == "__main__":
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)
