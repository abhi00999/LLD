from task import Task
from user import User
from typing import List

class ToDoAppService:
    __instance = None
    __users: List[User] = []
    __tasks: List[Task] = []

    def __init__(self):
        if ToDoAppService.__instance is not None:
            return {"This class is Singleton, FU"}
        self.__users = []
        self.__tasks = []
        ToDoAppService.__instance = self
    
    @staticmethod
    def get_instance():
        if not ToDoAppService.__instance:
            return ToDoAppService()
        return ToDoAppService.__instance
    
    def add_user(self, name: str, email: str):
        for obj in self.__users:
            if obj.name == name and obj.email == email:
                return "User already exist"
        user = User(name, email)
        self.__users.append(user)
        return user
    
    def add_task(self, id: str, user_id: str, name: str, desc: str, status: str):
        task = Task(id, user_id, name, desc, status)
        self.__tasks.append(task)
        return task
    
    def delete_task(self, id: str):
        new_task = []
        for task in self.__tasks:
            if task.get_id() == id:
                continue
        new_task.append(task)
        self.__tasks = new_task
    
    def get_all_user_task(self, user_id: str):
        user_tasks = []
        for task in self.__tasks:
            if task.get_user_id() == user_id:
                user_tasks.append(task.__dict__)
        return user_tasks