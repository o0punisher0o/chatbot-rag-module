from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.model_stub import SimpleKB

app = FastAPI(title="Chatbot RAG Module - Minimal Demo", version="0.1.0")

kb = SimpleKB()  # loads sample knowledge base

class AskRequest(BaseModel):
    question: str

@app.get('/health')
def health():
    return {'status': 'ok'}

@app.post('/ask')
def ask(req: AskRequest):
    q = req.question.strip()
    if not q:
        raise HTTPException(status_code=400, detail='Question is empty')
    answer, score, source = kb.answer(q)
    return {'question': q, 'answer': answer, 'score': score, 'source': source}

