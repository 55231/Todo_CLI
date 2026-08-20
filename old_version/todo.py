#  todo.py负责业务逻辑，支持add/delete/update/list/search/complete等操作

todos = []

def list_todos():
    if not todos:
        print("没有待办事项。")
    else:
        print("待办事项列表：")
        for i, todo in enumerate(todos, 1):
            print(f"{i}. {todo['title']} - {'已完成' if todo['completed'] else '未完成'}")


def add_todo():
    while True:
        title = input("请输入待办事项标题：")
        if not title:
            print("标题不能为空，请重新输入。")
            continue
        elif any(todo['title'] == title for todo in todos):
            print("待办事项已存在，请重新输入。")
            continue
        todos.append({"title": title, "completed": False})
        print(f"已添加待办事项：{title}")
        break


def delete_todo():
    title = input("请输入要删除的待办事项标题：")
    for todo in todos:
        if todo['title'] == title:
            todos.remove(todo)
            print(f"已删除待办事项：{title}")
            return
    print("未找到该待办事项。")        


def update_todo():
    title = input("请输入要更新的待办事项标题：")
    for todo in todos:
        if todo['title'] == title:
            new_title = input("请输入新的标题：")
            if not new_title:
                print("标题不能为空，请重新输入。")
                return
            elif any(t['title'] == new_title for t in todos):
                print("待办事项已存在，请重新输入。")
                return
            todo['title'] = new_title
            print(f"已更新待办事项：{new_title}")
            return
    print("未找到该待办事项。")

    
def search_todos():
    keyword = input("请输入要搜索的关键字：")
    found_todos = [todo for todo in todos if keyword in todo['title']]
    if not found_todos:
        print("未找到相关待办事项。")
    else:
        print("搜索结果：")
        for i, todo in enumerate(found_todos, 1):
            print(f"{i}. {todo['title']} - {'已完成' if todo['completed'] else '未完成'}")    


def complete_todo():
    title = input("请输入要标记为已完成的待办事项标题：")
    for todo in todos:
        if todo['title'] == title:
            todo['completed'] = True
            print(f"已标记待办事项为已完成：{title}")
            return
    print("未找到该待办事项。")

