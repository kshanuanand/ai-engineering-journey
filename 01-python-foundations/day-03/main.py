from server_utils import get_server_count, get_active_servers, get_stopped_servers
import json
if __name__ == "__main__":
    with open("servers.json", 'r') as file:
        data = json.load(file)
    servers = data.get("servers")
    print(f"Server count: {get_server_count(servers)}")
    print(f"Active servers: {get_active_servers(servers)}")
    print(f"Stopped servers: {get_stopped_servers(servers)}")
