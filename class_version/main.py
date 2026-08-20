# 将todo_cli中的main.py改为class TodoManager，表示待办事项管理器，包含属性todos（待办事项列表）和方法add_todo()、delete_todo()、update_todo()、list_todos()、search_todos()、complete_todo()。

import todo
from storage import Storage

# 4. **main.py** - 命令行交互
#    - 创建 TodoManager 实例
#    - 实现菜单交互
#    - 简洁调用：`manager.add_todo()`、`manager.delete_todo()` 等

def main():
    storage = Storage()  # 创建Storage实例
    manager = todo.TodoManager(storage)  # 创建TodoManager实例
    manager.load()  # 从存储中加载待办事项

    while True:
        print("\n待办事项管理系统")
        print("1. 列出所有待办事项")
        print("2. 添加待办事项")
        print("3. 删除待办事项")
        print("4. 更新待办事项")
        print("5. 搜索待办事项")
        print("6. 标记待办事项为已完成")
        print("7. 退出系统")

        choice = input("请输入操作编号：")

        if choice == "1":
            manager.list_todos()
        elif choice == "2":
            title = input("请输入待办事项标题：")
            manager.add_todo(title)
        elif choice == "3":
            title = input("请输入要删除的待办事项标题：")
            manager.delete_todo(title)
        elif choice == "4":
            old_title = input("请输入要更新的待办事项标题：")
            new_title = input("请输入新的标题：")
            manager.update_todo(old_title, new_title)
        elif choice == "5":
            keyword = input("请输入搜索关键字：")
            manager.search_todos(keyword)
        elif choice == "6":
            title = input("请输入要标记为已完成的待办事项标题：")
            manager.complete_todo(title)
        elif choice == "7":
            print("退出系统。")
            break
        else:
            print("无效的操作编号，请重新输入。")


if __name__ == "__main__":
    main()