import json
import logging

logging.basicConfig(
    filename="automation.log",
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logging.info("Script execution started.")
file_name = "servers.json"
try:
    with open(file_name, "r", encoding="utf-8") as file:
        data = json.load(file)
except FileNotFoundError:
    logging.error(f"Could not find the file {file_name}")
except json.JSONDecodeError:
    logging.error("Invalid JSON format")
else:
    if "servers" not in data:
        logging.error("Missing 'servers' key")
        raise ValueError("Missing 'servers' key")
    servers = data.get("servers")
    if not isinstance(servers, list):
        logging.error("Servers is not a list")
        raise ValueError("Servers is not a list")
    logging.info("Inventory loaded succesfully.")

    total_server_len = len(servers)
    active_servers = [server.get('name') for server in servers if server.get('status').lower() == "active"]
    active_servers_len = len(active_servers)
    stopped_servers = [server.get('name') for server in servers if server.get('status').lower() == "stopped"]
    stopped_servers_len = len(stopped_servers)
    logging.info(f"Total servers: {total_server_len}")
    logging.info(f"Active servers: {active_servers_len}")
    logging.info(f"Stopped servers: {stopped_servers_len}")
    high_cpu = [server.get('name') for server in servers if server.get('cpu') >= 8]
    logging.warning(f"Servers {','.join(high_cpu)} has high cpu.")
    print("========== SERVER INVENTORY ==========")
    print(f"Total servers: {active_servers_len}")
    print(f"Active servers: {active_servers_len}")
    print(f"Stopped servers: {stopped_servers_len}")
    print("======================================")
finally:
    logging.info("Script execution completed")
