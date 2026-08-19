#  storage.py负责数据存储，支持保存为JSON格式，保存在todos.json文件中

import json
from pathlib import Path # 方便获取当前文件的路径，并在同一目录下创建todos.json文件


DATA_FILE = Path(__file__).with_name("todos.json") # 定义数据文件路径


def load_todos():
    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("todos.json 内容不是合法 JSON，已重置为空列表。")
        return []


def save_todos(todos):
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(todos, file, ensure_ascii=False, indent=2)


