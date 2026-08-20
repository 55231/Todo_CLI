#  将todo_cli中的todo.py改为class Todo，表示一个待办事项，包含属性title和completed，以及方法mark_complete()。

# 1. **class Todo** - 表示一个待办事项
#    - 属性：`title`（标题）、`completed`（完成状态）
#    - 方法：`mark_complete()`（标记为已完成）、`to_dict()`（转为字典用于保存）



# 定义Todo类，表示一个待办事项
class Todo:
    def __init__(self, title, completed=False):
        self.title = title  # 待办事项的标题
        self.completed = completed  # 待办事项是否已完成，默认为False


    def mark_complete(self):
        """将待办事项标记为已完成"""
        self.completed = True
        

    def to_dict(self):
        """将待办事项转为字典用于保存"""
        return {"title": self.title, "completed": self.completed}
    

# 3. **class TodoManager** - 表示待办管理器
#    - 属性：`todos`（Todo 对象列表）、`storage`（Storage 实例）
#    - 方法：`load()`（从存储加载）、`save()`（保存到存储）、`add_todo(title)`、`delete_todo(title)`、`update_todo(old_title, new_title)`、`list_todos()`、`search_todos(keyword)`、`complete_todo(title)`

# 定义TodoManager类，表示待办事项管理器
class TodoManager:
    def __init__(self, storage):
        self.todos = []  # 待办事项列表，存储Todo对象
        self.storage = storage  # Storage实例，用于数据存储

    def load(self):
        """从存储加载待办事项"""
        todos_data = self.storage.load_todos()
        self.todos = [Todo(**data) for data in todos_data]

    def save(self):
        """保存待办事项到存储"""
        todos_data = [todo.to_dict() for todo in self.todos]
        self.storage.save_todos(todos_data)

    def add_todo(self, title):
        if not title.strip():
            print("标题不能为空,请重新输入: ")
            return False
        if any(todo.title == title for todo in self.todos):
            print("待办事项已存在,请重新输入: ")
            return False
        new_todo = Todo(title)
        self.todos.append(new_todo)
        self.save()
        print(f"已添加待办事项：{title}")
        return True

    def delete_todo(self, title):
        original_count = len(self.todos) # 先把原始的待办事项数量保存下来
        self.todos = [todo for todo in self.todos if todo.title != title]
        if len(self.todos) < original_count: # 如果删除后待办事项数量减少，说明找到了并删除了该待办事项
            self.save()
            print(f"已删除待办事项：{title}")
            return True
        print("未找到该待办事项，请重新输入: ")
        return False

    def update_todo(self, old_title, new_title):
        """更新指定标题的待办事项"""
        for todo in self.todos:
            if todo.title == old_title:
                todo.title = new_title
                break
        self.save()

    def list_todos(self):
        """列出所有待办事项"""
        for idx, todo in enumerate(self.todos, start=1):
            if not self.todos:
                print("没有待办事项。")
                return
            status = "已完成" if todo.completed else "未完成"
            print(f"{idx}. {todo.title} - {status}")

    def search_todos(self, keyword):
        """搜索包含关键字的待办事项"""
        results = [todo for todo in self.todos if keyword in todo.title]
        for idx, todo in enumerate(results, start=1):
            if not results:
                print("未找到相关待办事项，请重新输入: ")
                return
            status = "已完成" if todo.completed else "未完成"
            print(f"{idx}. {todo.title} - {status}")

    def complete_todo(self, title):
        """将指定标题的待办事项标记为已完成"""
        for todo in self.todos:
            if todo.title == title:
                todo.mark_complete()
                break
        self.save()