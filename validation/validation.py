import json
from shared.rabbitmq_client import consume, publish
 
def callback(ch, method, properties, body):
    data = json.loads(body)
    data["status"] = "resolved"   # Simplified for MVP
    publish("incident.validated", data)
 
consume("incident.processed", callback)

