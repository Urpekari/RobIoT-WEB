import json

class Sensor_info():
    
    id = 0
    drone_sensor = None
    value = 0.0
    timestamp = None

    def __init__(self, entryInfo, drone_sensor):
        self.id = entryInfo[0]
        self.drone = drone_sensor
        self.content = entryInfo[2]
        self.timestamp = entryInfo[3]

    def toJSON(self):
        return json.dumps(self, default=lambda o: o.__dict__)