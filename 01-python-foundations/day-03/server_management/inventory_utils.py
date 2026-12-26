def get_server_count(servers):
    return len(servers)

def get_status_summary(servers):
    valid_status_list = ['ACTIVE', 'STOPPED', 'ERROR']
    status_summary = {}
    for server in servers:
        server_status = server.get("status")
        if server_status != "" and server_status is not None and server_status in valid_status_list:
            if server_status.lower() not in status_summary:
                status_summary[server_status.lower()] = 0
            status_summary[server_status.lower()] += 1
    return status_summary
