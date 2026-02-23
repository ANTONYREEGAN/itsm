from fastapi import FastAPI, Request
from shared.rabbitmq_client import publish
 
app = FastAPI()
 
@app.post("/incident")
async def receive_incident(request: Request):
    data = await request.json()
    publish("incident.created", data)
    return {"status": "received"}

