import json

class Admins():
    
    id = 0
    user = None
    

    def __init__(self, entryInfo, user):
        self.id = entryInfo[0]
        self.user = user

    def toJSON(self):
        return json.dumps(self, default=lambda o: o.__dict__)