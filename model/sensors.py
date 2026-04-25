import json

class Sensors():
    
    id = 0
    name = ""
    type = ""
    description = ""

    def __init__(self, entryInfo):
        self.id = entryInfo[0]
        self.name = entryInfo[1]
        self.type = entryInfo[2]
        self.description = entryInfo[3]

    def toJSON(self):
        return json.dumps(self, default=lambda o: o.__dict__)