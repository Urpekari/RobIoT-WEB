import json

class Drone_Sensor():
    
    id = 0
    drone = None
    sensor = None
    nickname = ""

    def __init__(self, entryInfo, drone, sensor):
        self.id = entryInfo[0]
        self.drone = drone
        self.sensor = sensor
        self.nickname = entryInfo[3]

    def toJSON(self):
        return json.dumps(self, default=lambda o: o.__dict__)