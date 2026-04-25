import json

class Messages():
    
    id = 0
    drone = None
    content = ""
    timestamp = None

    def __init__(self, entryInfo, drone):
        self.id = entryInfo[0]
        self.drone = drone
        self.content = entryInfo[2]
        self.timestamp = entryInfo[3]

    def toJSON(self):
        return json.dumps(self, default=lambda o: o.__dict__)