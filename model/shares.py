import json

class Shares():
    
    id = 0
    user = None
    drone = None
    auth = None

    def __init__(self, entryInfo, user, auth, drone):
        self.id = entryInfo[0]
        self.user = user
        self.auth = auth
        self.drone = drone

    def toJSON(self):
        return json.dumps(self, default=lambda o: o.__dict__)