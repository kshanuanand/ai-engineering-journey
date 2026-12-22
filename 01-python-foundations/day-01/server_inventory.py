servers = [
    {"name": "prod01", "cpu": 8, "memory": 16, "status": "ACTIVE"},
    {"name": "prod02", "cpu": 4, "memory": 8, "status": "STOPPED"},
    {"name": "prod03", "cpu": 16, "memory": 32, "status": "ACTIVE"},
    {"name": "dev01", "cpu": 2, "memory": 4, "status": "ACTIVE"},
    {"name": "dev02", "cpu": 4, "memory": 8, "status": "ERROR"}
]
import json
# Write your logic below

server_summary['total'] = len(servers)
high_cpu_server = []
def get_server_summary():
  server_summary = {}
  server_summary['stopped'] = 0
  server_summary['active'] = 0
  server_stopped = 0
  server_active = 0
  server_error = 0
  for server in servers:
    if server['status'] == 'ACTIVE':
      server_active += 1
    if server['status'] == 'STOPPED':
      server_stopped += 1
    if server['status'] == 'ERROR':
      server_error += 1
    if server['cpu'] >= 8:
      high_cpu_server.append(server['name'])
  server_summary['stopped'] = server_stopped
  server_summary['active'] = server_active
  return server_summary

println(f'Total Servers: {total_servers}')
println(f'Active Servers: {server_active}')
println(f'Stopped Servers: {server_stopped}')
println()
println(f'High CPU Servers: {" ".join(high_cpu_servers)}')
println()
print(json.dumps(get_server_summary(), indent=4))





