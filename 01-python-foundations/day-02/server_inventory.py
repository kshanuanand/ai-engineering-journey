import json
import sys

try:
    with open("servers.json", "r", encoding="utf-8") as file:
        data = json.load(file)
except FileNotFoundError:
    print("Server inventory file not found ")
    sys.exit(10)
except json.JSONDecodeError:
    print("Invalid JSON format")
    sys.exit(20)

if not isinstance(data.get("servers"),list):
    sys.exit(30)

servers = data.get("servers")

active_servers = [server.get("name") for server in servers if server.get("status") == "ACTIVE"]
big_cpu = [server.get("name") for server in servers if server.get("cpu") >= 8]
big_ram = [server.get("name") for server in servers if server.get("memory") >= 16]
server_summary = {}
valid_status_list = ['ACTIVE', 'STOPPED', 'ERROR']
server_summary["total"] = len(servers)
for server in servers:
    server_status = server.get("status")
    if server_status != "" and server_status is not None and server_status in valid_status_list:
        if server_status.lower() not in server_summary:
            server_summary[server_status.lower()] = 0
        server_summary[server_status.lower()] += 1

with open("server_summary.json", "w", encoding="utf-8") as file:
    json.dump(server_summary, file, indent=4)

print(f"Total servers: {server_summary.get('total')}")
print(f"Active servers: {server_summary.get('active')}")
print(f"Stopped servers: {server_summary.get('stopped')}")
print(f"Error servers: {server_summary.get('error')}")
print(f"High CPU servers: {','.join(big_cpu)}")
print(f"High memory servers: {','.join(big_ram)}")
