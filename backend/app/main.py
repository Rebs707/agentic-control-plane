from fastapi import FastAPI

app = FastAPI(
    title="Agentic Control Plane",
    version="1.0.0"
)

@app.get("/")
def root():
    return {
        "status": "running",
        "service": "Agentic Control Plane"
    }
