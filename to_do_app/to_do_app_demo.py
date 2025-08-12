from main import ToDoAppService


class ToDoAppDemo:
    @staticmethod
    def main():
        to_do_app = ToDoAppService.get_instance()
        user1 = to_do_app.add_user("u1","a@b.com")
        user2 = to_do_app.add_user("u2","v@69.com")

        user1_id = user1.get_id()
        user2_id = user2.get_id()

        task1 = to_do_app.add_task("1", user1_id, "task1", "do somthn", "pending")
        task2 = to_do_app.add_task("2", user2_id, "task1", "do somthn 2", "pending")

        print(to_do_app.get_all_user_task(user1_id))
        print('\n')
        print(to_do_app.get_all_user_task(user2_id))



if __name__ == "__main__":
    ToDoAppDemo.main()
