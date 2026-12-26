class Server:
    valid_status = ['ACTIVE', 'STOPPED', 'ERROR']
    def __init__(self, name, cpu, memory, status):
        self.name = name
        self.cpu = cpu
        self.memory = memory
        self.status = status


    def is_active(self):
        return self.status is not None and self.status in valid_status and self.status == 'ACTIVE'

    def get_details(self):
        return(f"{self.name}: CPU={self.cpu}, RAM={self.memory}BG)")

