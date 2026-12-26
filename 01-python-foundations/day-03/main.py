from server_management import (
    get_active_servers,
    get_stopped_servers,
    get_server_count,
    get_status_summary
    Server
)

import sys
import json

file_name = "servers.json"
try:
    with open(file_name, "r", encoding="utf-8") as file:
        data = json.load(file)
except FileNotFoundError:
    print("Server inventory file not found ")
    sys.exit(10)
except json.JSONDecodeError:
    print("Invalid JSON format")
    sys.exit(20)

servers = data.get("servers")

print(f'Total servers: {get_server_count(servers)}')
print(f'Active servers: {get_active_servers(servers)}')
print(f'Stopped servers: {get_stopped_servers(servers)}')
print('Status summary:')
print(f'{json.dumps(get_status_summary(servers), indent=4)}')

the_servers = [
    Server("prod01", 8, 16, "ACTIVE"),
    Server("prod02", 4, 8, "STOPPED"),
    Server("prod03", 16, 32, "ACTIVE")
]

for theServer in the_servers:
    print(f"{theServer.get_details()}")

the_active_servers = [theServer.name for theServer in the_servers if theServer.is_active()]
print(f"Active Servers: {the_active_servers}")
the_high_cpu_servers = [theServer.name for theServer in the_servers if theServer.has_high_cpu()]
print(f"High CPU servers: {the_high_cpu_servers}")
the_high_memory_servers = [theServer.name for theServer in the_servers if theServer.has_high_memory()]
print(f"High memory servers: {the_high_memory_servers}")
