import json

try:
    with open("servers.json", "r") as file:
        data = json.load(file)
except FileNotFoundError:
    print("Server inventory file not found ")
    exit(10)
except json.JSONDecodeError:
    print("Invaid JSON format")
    exit(10)

servers = data.get("servers")

active_servers = [server.get("name") for server in servers if server.get("ACTIVE") == "ACTIVE"]
big_cpu = [server.get("name") for server in servers if server.get("cpu") >= 8]
big_ram = [server.get("name") for server in servers if server.get("memory") >= 16]
server_summary = {
    "total": 0,
    "active": 0,
    "stopped": 0,
    "error": 0
}
server_summary["total"] = len(servers)
for server in servers:
    server_summary[server.get("status").lower()] += 1

with open("server_summary.json", "w") as file:
    json.dump(server_summary,file, indent=4)

print(f"Total servers: {server_summary.get('total')}")
print(f"Active servers: {server_summary.get('active')}")
print(f"Stopped servers: {server_summary.get('stopped')}")
print(f"Error servers: {server_summary.get('error')}")
print(f"High CPU servers: {','.join(big_cpu)}")
print(f"High memory servers: {','.join(big_ram)}")
