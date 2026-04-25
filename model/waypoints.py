import json

class Waypoints():
    
    id = 0
    mission = None
    longitude = 0.0
    latitude = 0.0
    altitude = 0.0
    radius = 0.0
    status = ""

    def __init__(self, entryInfo, mission):
        self.id = entryInfo[0]
        self.mission = mission
        self.longitude = entryInfo[2]
        self.latitude = entryInfo[3]
        self.altitude = entryInfo[4]
        self.radius = entryInfo[5]
        self.status = entryInfo[6]

    def toJSON(self):
        return json.dumps(self, default=lambda o: o.__dict__)