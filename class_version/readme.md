## 用 Class 重构todo_cli版本

### 新需求：
用 Class 的方式重写 todo_cli，要求如下：

1. **class Todo** - 表示一个待办事项
   - 属性：`title`（标题）、`completed`（完成状态）
   - 方法：`mark_complete()`（标记为已完成）、`to_dict()`（转为字典用于保存）

2. **class Storage** - 表示数据存储层
   - 方法：`load_todos()`（从 JSON 加载并返回待办字典列表）、`save_todos(todos_data)`（保存待办字典列表到 JSON）  
   - 职责：只处理 JSON 文件的读写，不涉及 Todo 对象逻辑

3. **class TodoManager** - 表示待办管理器
   - 属性：`todos`（Todo 对象列表）、`storage`（Storage 实例）
   - 方法：`load()`（从存储加载）、`save()`（保存到存储）、`add_todo(title)`、`delete_todo(title)`、`update_todo(old_title, new_title)`、`list_todos()`、`search_todos(keyword)`、`complete_todo(title)`

4. **main.py** - 命令行交互
   - 创建 TodoManager 实例
   - 实现菜单交互
   - 简洁调用：`manager.add_todo()`、`manager.delete_todo()` 等

### 新思路：

1. **Storage 层**：负责"JSON ↔ 字典列表"的转换
   - `load_todos()` 返回：`[{"title": "...", "completed": False}, ...]`
   - `save_todos(todos_data)` 接收同样格式的数据

2. **Todo 类**：表示单个待办对象
   - 提供 `to_dict()` 方法便于序列化
   - 提供 `mark_complete()` 方法修改状态

3. **TodoManager 类**：核心业务逻辑
   - 在 `__init__()` 中调用 `load()` 初始化
   - 在 `load()` 中调用 `storage.load_todos()`，把字典转成 Todo 对象
   - 在 `save()` 中调用 `storage.save_todos()`，把 Todo 对象转成字典
   - 每个修改方法（add/delete/update/complete）都自动调用 `save()`

4. **main.py**：命令行入口
   - `manager = TodoManager()`
   - 菜单交互只需简单调用 `manager.add_todo()` 等方法
   - 不需要显式调用 `save_todos()`