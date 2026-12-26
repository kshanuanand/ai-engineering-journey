class Server:
    def __init__(self, name, cpu, memory, status):
        self.name = name
        self.cpu = cpu
        self.memory = memory
        self.status = status
    
    def is_active(self):
        return self.status != "" and self.status is not None and self.status.lower() == "active"

    def is_stopped(self):
        return self.status != "" and self.status is not None and self.status.lower() == "stopped"

    def has_high_cpu(self):
        return self.cpu is not None and isinstance(self.cpu, int) and self.cpu >= 8

    def has_high_memory(self):
        return self.memory is not None and isinstance(self.memory, int) and self.memory >= 16

    def get_details(self):
        return f"{self.name}: CPU={self.cpu}, RAM={self.memory}, STATUS={self.status}"
