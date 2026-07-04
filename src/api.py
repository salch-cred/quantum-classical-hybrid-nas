from fastapi import FastAPI
from src.nas_agent import QuantumNASAgent

app = FastAPI(title="Quantum Classical Hybrid NAS API")
agent = QuantumNASAgent()

@app.post("/search")
def search():
    config = agent.search_best_configuration()
    return {"best_configuration": config}
