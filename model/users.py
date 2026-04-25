import json

class Users():
    
    id = 0
    username = ""
    password = ""
    name = ""
    email = ""

    def __init__(self, entryInfo):
        self.id = entryInfo[0]
        self.username = entryInfo[1]
        self.password = entryInfo[2]
        self.name = entryInfo[3]
        self.email = entryInfo[4]

    def toJSON(self):
        return json.dumps(self, default=lambda o: o.__dict__)