import json

file_name = intput("Enter filename: ").strip()

try:
    with open(file_name, "r", encoding="utf-8") as file:
        data = json.load(file)
except fileNotFoundError:
    print(f"ERROR: {file_name} not found")
except JSONDecodeError:
    print(f"Error: Invalid JSON format")
else:
    servers = data.get('servers')
    print(f"{len(servers)} servers loaded succesfully")
finally:
    print("Program execution completed.")
