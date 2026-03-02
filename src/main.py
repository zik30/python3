import flet as ft
from database import Database

def main(page: ft.Page):
    page.title = 'web application for todo list'
    # todo_list = []
    page.data = 0
    db = Database('db.sqlite3')
    db.create_tables()

    todos = db.all_todo()
    print(todos)

    def get_rows() -> list[ft.Row]:
        rows = []
        for todo in db.all_todo():
            rows.append(
                ft.Row(
                    controls = [
                        ft.Text(value=f'Task: {todo[1]}', size=30),
                        ft.Text(value=f'Category {todo[2]}', size=30, color=ft.Colors.BLUE),
                        ft.IconButton(icon=ft.Icons.EDIT, icon_color=ft.Colors.PINK, icon_size=20),
                        ft.IconButton(icon=ft.Icons.DELETE, icon_color=ft.Colors.RED, icon_size=20, on_click=delete_todo, data=todo[0])
                    ]
                )
            )
        return rows


    def add_todo(e):
        # todo_list.append(ft.Text(value=todo))
        # todo_list_area.controls = [t for t in todo_list]

        db.add_todo(task_input.value, category_input.value)
        todo_list_area.controls = get_rows()

        task_input.value = ''
        category_input.value = ''
        todo_count_text.value = f'Total is {db.count_todos()} tasks'

        page.update()

    def delete_todo(e):
        print(f'in delete_todo {e.control.data}')
        db.delete_todo(e.control.data)
        todo_list_area.controls = get_rows()
        todo_count_text.value = f'Total is {db.count_todos()} todos'
        page.update()

    title = ft.Text(value='Todo list! ', size=30)
    task_input = ft.TextField(label='write your task')
    category_input = ft.TextField(label = 'write your category')
    add_button = ft.ElevatedButton('Add', on_click=add_todo)
    todo_count_text = ft.Text(value=f'Counted {db.count_todos()} tasks', size=28)
    todo_list_area = ft.Column(controls = get_rows(), scroll='auto', expand=True)

    form_area = ft.Row(controls=[task_input,category_input, add_button])

    page.add(title, form_area, todo_count_text, todo_list_area)

ft.run(main)
