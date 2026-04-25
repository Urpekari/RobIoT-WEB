import json

class Auth():
    
    id = ""

    def __init__(self, entryInfo):
        self.id = entryInfo

    def toJSON(self):
        return json.dumps(self, default=lambda o: o.__dict__)