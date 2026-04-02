from fastapi import FastAPI
from pydantic import BaseModel
from src.pipeline import analyze_request

app = FastAPI(
    title="Intelligent NLP Assistant API",
    description="Backend service for predicting user intent, extracting entities, and generating responses."
)

class Query(BaseModel):
    text: str

@app.get("/")
def read_root(q: str = None):
    """
    Primary endpoint for manual testing and quick query analysis.
    Usage Example: /?q=book a flight ticket
    """
    if q:
        return analyze_request(q)

    # Instruction dashboard for the user
    return {
        "status": "online",
        "endpoints": {
            "get_test": "/?q=[your query]",
            "post_predict": "/predict (requires JSON body)",
            "api_docs": "/docs"
        }
    }

@app.post("/predict")
def predict(query: Query):
    """
    Production endpoint for processing complex intent/entity extraction.
    """
    return analyze_request(query.text)

if __name__ == "__main__":
    import uvicorn
    # To start the server manually: python app.py
    uvicorn.run(app, host="0.0.0.0", port=8000)
