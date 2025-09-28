from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import json
from typing import List, Dict

json_file_path = 'backends/dictionnaire_gemma.json'


def read_json() -> List[Dict]:
    try:
        with open(json_file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            if not isinstance(data, list):
                data = []
    except FileNotFoundError:
        data = []
    return data

def write_json(data: List[Dict]):
    with open(json_file_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Mot(BaseModel):
    texte: str
    category: str 

class ChatMessage(BaseModel):
    message: str


@app.post("/dictionnaire")
def dictionnaire_endpoint(mot: Mot) -> Dict:
    query = mot.texte.lower()
    print(f"Reçu le mot: {query} category: {mot.category}")

    entry = {"text": query, "category": mot.category}

    data = read_json()
    data.append(entry)
    
    write_json(data)

    return entry


@app.get("/")
def read_dictionnaire() -> List[Dict]:
    data = read_json()
    return data


@app.post("/assistant")
def assistant_endpoint(msg: ChatMessage) -> Dict:
    user_text = msg.message.strip()
    
    print(f"Message: {user_text}")
    
    entry = {"text": user_text}
    data = read_json()
    data.append(entry)
    
    write_json(data)

    return {"text": user_text}
