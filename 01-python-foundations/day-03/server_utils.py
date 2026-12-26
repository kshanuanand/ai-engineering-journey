def get_active_servers(servers):
    return [server.get("name") for server in servers if server.get("status") == "ACTIVE"]

def get_stopped_servers(servers):
    return [server.get("name") for server in servers if server.get("status") == "STOPPED"]
def get_server_count(servers):
    return len(servers)
