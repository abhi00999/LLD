

class Task:
    def __init__(self, id: str, user_id: str, name: str, desc: str, status: str):
        self.__id = id
        self.__user_id = user_id
        self.name = name
        self.desc = desc
        self.status = status
    
    def update_task(self, task: "Task", values: dict):
        # val - {"name": "New name", "desc": "new desc"}
        for key, value in values.items():
            setattr(task, key, value)
        
    def get_id(self):
        return self.__id
    
    def get_user_id(self):
        return self.__user_id
    
    # test with if we can modify using __id
    
