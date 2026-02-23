import json
import requests
from shared.rabbitmq_client import consume, publish
 
OLLAMA_URL = "http://ollama:11434/api/generate"
 
def classify(ticket):
    prompt = f"""
    Extract IP and issue type (service_down, cpu_high, disk_full)
    from: {ticket['description']}
    Return JSON only.
    """
    response = requests.post(OLLAMA_URL, json={
        "model": "llama3",
        "prompt": prompt,
        "stream": False
    })
    return json.loads(response.json()["response"])
 
def callback(ch, method, properties, body):
    ticket = json.loads(body)
    result = classify(ticket)
    result["ticket"] = ticket
    publish("incident.classified", result)
 
consume("incident.created", callback)

