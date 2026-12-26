from server_management import (
    get_active_servers,
    get_stopped_servers,
    get_server_count,
    get_status_summary
)

import sys
from pathlib import Path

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
