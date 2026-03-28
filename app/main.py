from fastapi import FastAPI
import socket

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/")
def home():
    return {"message": "Hello from Docker FastAPI 🚀"}

@app.get("/api/")
def api():
    return {"data": "Docker API working","instance": socket.gethostname()}