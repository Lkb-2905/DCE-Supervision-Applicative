from fastapi import FastAPI, Response
from prometheus_fastapi_instrumentator import Instrumentator
import random
import time
import uvicorn

app = FastAPI(title="App Supervision Mock")

# Instrumentation Prometheus
Instrumentator().instrument(app).expose(app)

@app.get("/api/v1/health")
def health_check():
    return {"status": "ok"}

@app.get("/api/v1/data")
def get_data():
    # Simulation de latence
    time.sleep(random.uniform(0.1, 0.5))
    return {"data": [1, 2, 3, 4, 5]}

@app.get("/api/v1/error")
def trigger_error(response: Response):
    # Simulation d'erreur aléatoire
    if random.random() < 0.3:
        response.status_code = 500
        return {"error": "Internal Server Error"}
    elif random.random() < 0.5:
        response.status_code = 404
        return {"error": "Not Found"}
    
    return {"status": "success"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
