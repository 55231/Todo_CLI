写一个Todo CLI程序，要求如下：
 1.支持add/delete/update/list/search/complete等命令
 2.数据保存为JSON格式，保存在todos.json文件中
 3.mian.py、todo.py、storage.py共三个文件.


思路：1. 再写一个简单的业务逻辑，支持add/delete/update/list/search/complete等操作
    2. 先写一个简单的命令行交互，支持add/delete/update/list/search/complete等命令
    3. 再写一个简单的数据存储，支持保存为JSON格式，保存在todos.json文件中
    4. 最后把三个部分整合起来，形成一个完整的Todo CLI程序
    5. 代码结构：main.py、todo.py、storage.py三个文件，分别负责命令行交互、业务逻辑、数据存储.


遇到问题：运行时数据未存储到json文件中，是由于在todo.py中，todos列表是一个全局变量，而在main.py中，load_todos()函数返回的列表是一个新的列表，并没有和todo.py中的todos列表共享同一个引用。因此，在main.py中对todos列表的修改并不会影响到todo.py中的todos列表，也就无法保存到json文件中。

解决方法：在main.py中，将load_todos()函数返回的列表赋值给todo.todos，这样就可以和todo.py中的todos列表共享同一个引用了。这样，在main.py中对todos列表的修改就会影响到todo.py中的todos列表，也就可以保存到json文件中了。

---

## 用 Class 重构版本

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

### 关键优势：
- ✅ 职责清晰：Storage 只管文件，TodoManager 只管逻辑，Todo 只表示数据
- ✅ 数据一致性：每个修改都自动保存，不会漏
- ✅ 易于扩展：要加功能（如撤销、排序）很容易
- ✅ 代码可读性更高