from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Smart Compare and Buy API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"project": "Smart Compare and Buy", "status": "running"}

@app.get("/api/health")
def health():
    return {"status": "healthy"}

@app.get("/api/best-deal")
def best_deal():
    return {
        "best_deal": {
            "platform": "Blinkit",
            "price": 120,
            "delivery_fee": 20,
            "total": 140
        }
    }
