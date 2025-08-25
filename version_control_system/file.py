from version import Version

class File:
    def __init__(self, id: str, name: str, version: Version, content: str):
        self.id = id
        self.name = name
        self.version = version
        self.content = content
    
    def fetch_current_version(self):
        return self.version
    
    



