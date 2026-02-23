import json
import paramiko
from shared.rabbitmq_client import consume, publish
 
CPU_THRESHOLD = 80
DISK_THRESHOLD = 80
 
def ssh_command(ip, command):
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    ssh.connect(ip, username="ubuntu", key_filename="/keys/id_rsa")
    stdin, stdout, stderr = ssh.exec_command(command)
    output = stdout.read().decode()
    ssh.close()
    return output
 
def callback(ch, method, properties, body):
    data = json.loads(body)
    issue = data["issue_type"]
    ip = data["ip"]
 
    result = {"ticket": data["ticket"]}
 
    if issue == "service_down":
        service = data.get("service_name", "nginx")
        status = ssh_command(ip, f"systemctl is-active {service}")
        if "inactive" in status:
            ssh_command(ip, f"systemctl restart {service}")
        result["action"] = "service_checked"
 
    elif issue == "cpu_high":
        result["action"] = "cpu_checked"
 
    elif issue == "disk_full":
        ssh_command(ip, "find /var/log -type f -mtime +10 -delete")
        result["action"] = "disk_cleaned"
 
    publish("incident.processed", result)
 
consume("incident.classified", callback)

