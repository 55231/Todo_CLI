# 将todo_cli中的storage.py改为class Storage，表示数据存储，包含方法load_todos()和save_todos()，用于从JSON文件中加载和保存待办事项列表。
import json
from pathlib import Path # 方便获取当前文件的路径，并在同一目录下创建todos.json文件

# 2. **class Storage** - 表示数据存储层
#    - 方法：`load_todos()`（从 JSON 加载并返回待办字典列表）、`save_todos(todos_data)`（保存待办字典列表到 JSON）
#    - 职责：只处理 JSON 文件的读写，不涉及 Todo 对象逻辑

# 定义Storage类，包含方法load_todos()和save_todos()，用于从JSON文件中加载和保存待办事项列表。
class Storage:
    DATA_FILE = Path(__file__).with_name("todos.json") # 定义数据文件路径

    @staticmethod # 静态方法，不依赖于类实例
    def load_todos():
        """从 JSON 文件加载待办事项列表"""
        try:
            with Storage.DATA_FILE.open("r", encoding="utf-8") as file:
                return json.load(file)
        except FileNotFoundError:
            return []
        except json.JSONDecodeError:
            print("todos.json 内容不是合法 JSON，已重置为空列表。")
            return []

    @staticmethod
    def save_todos(todos_data):
        """将待办事项列表保存到 JSON 文件"""
        with Storage.DATA_FILE.open("w", encoding="utf-8") as file:
            json.dump(todos_data, file, ensure_ascii=False, indent=2)