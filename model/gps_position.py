import json

class GPS_position():
    
    id = 0
    drone = None
    longitude = 0.0
    latitude = 0.0
    altitude = 0.0
    heading = 0.0
    roll = 0.0
    pitch = 0.0
    timestamp = None

    def __init__(self, entryInfo, drone):
        self.id = entryInfo[0]
        self.drone = drone
        self.longitude = entryInfo[2]
        self.latitude = entryInfo[3]
        self.altitude = entryInfo[4]
        self.heading = entryInfo[5]
        self.roll = entryInfo[6]
        self.pitch = entryInfo[7]
        self.timestamp = entryInfo[8]

    def toJSON(self):
        return json.dumps(self, default=lambda o: o.__dict__)