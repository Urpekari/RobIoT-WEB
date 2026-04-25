import json

class Missions():
    
    id = 0
    drone = None
    name = ""
    start = None
    end = None

    def __init__(self, entryInfo, drone):
        self.id = entryInfo[0]
        self.drone = drone
        self.name = entryInfo[2]
        self.start = entryInfo[3]
        self.end = entryInfo[4]

    def toJSON(self):
        return json.dumps(self, default=lambda o: o.__dict__)