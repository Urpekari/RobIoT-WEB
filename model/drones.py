import json

class Drones():
    
    id = 0
    name = ""
    type = ""
    owner = None
    description = ""

    def __init__(self, entryInfo, user):
        self.id = entryInfo[0]
        self.name = entryInfo[1]
        self.type = entryInfo[2]
        self.owner = user
        self.description = entryInfo[4]

    def toJSON(self):
        return json.dumps(self, default=lambda o: o.__dict__)