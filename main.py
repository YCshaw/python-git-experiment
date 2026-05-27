# main.py
import json
import os

DATA_FILE = "todo.json"

def load_todos():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def save_todos(todos):
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(todos, f, ensure_ascii=False, indent=4)

def add_todo(task):
    todos = load_todos()
    todos.append({"task": task, "done": False})
    save_todos(todos)
    print(f"已添加任务：{task}")

def show_todos():
    todos = load_todos()
    if not todos:
        print("暂无任务")
    else:
        print("任务列表：")
        for i, t in enumerate(todos, 1):
            status = "✔" if t["done"] else "✘"
            print(f"{i}. [{status}] {t['task']}")

if __name__ == "__main__":
    while True:
        print("\n1. 添加任务  2. 查看任务  3. 退出")
        choice = input("请选择操作：")
        if choice == '1':
            task = input("输入任务内容：")
            add_todo(task)
        elif choice == '2':
            show_todos()
        elif choice == '3':
            break
        else:
            print("无效输入")