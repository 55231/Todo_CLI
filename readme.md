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