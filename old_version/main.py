#  main.py负责命令行交互，支持add/delete/update/list/search/complete等命令

import todo
from storage import load_todos, save_todos

def main():
    todo.todos = load_todos()  # 从存储中加载待办事项，并和业务层共享同一个列表
    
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
            todo.list_todos()
        elif choice == "2":
            todo.add_todo()
            save_todos(todo.todos)
        elif choice == "3":
            todo.delete_todo()
            save_todos(todo.todos)
        elif choice == "4":
            todo.update_todo()
            save_todos(todo.todos)
        elif choice == "5":
            todo.search_todos()
        elif choice == "6":
            todo.complete_todo()
            save_todos(todo.todos)
        elif choice == "7":
            print("退出系统。")
            break
        else:
            print("无效的操作编号，请重新输入。")


if __name__ == "__main__":
    main()  