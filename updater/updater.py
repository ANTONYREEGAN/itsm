import json
import requests
from shared.rabbitmq_client import consume
 
SERVICENOW_URL = "https://your-instance.service-now.com/api/now/table/incident"
AUTH = ("admin", "password")
 
def callback(ch, method, properties, body):
    data = json.loads(body)
    ticket = data["ticket"]
    status = data["status"]
 
    requests.patch(
        f"{SERVICENOW_URL}/{ticket['sys_id']}",
        auth=AUTH,
        json={
            "state": "6" if status == "resolved" else "2",
            "work_notes": "Auto-processed by AI system"
        }
    )
 
consume("incident.validated", callback)

