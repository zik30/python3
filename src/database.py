import sqlite3

class Database:
    def __init__(self, path):
        self.path= path
        
    def create_tables(self):    
        with sqlite3.connect(self.path) as con:
            con.execute('''
                CREATE TABLE IF NOT EXISTS todos (
                    id INTEGER PRIMARY KEY,
                    task TEXT,
                    category TEXT
                )
            ''')
    
    def all_todo(self):
        with sqlite3.connect(self.path) as con:
            cursor = con.cursor()
            result = cursor.execute("SELECT * FROM todos")
            return result.fetchall()
        
    def count_todos(self):
        with sqlite3.connect(self.path) as con:
            cursor = con.cursor()
            result = cursor.execute('SELECT COUNT(*) FROM todos')
            return result.fetchone()[0]

    def add_todo(self, task: str, category: str):

        print(task, category, ' in database add_todo')

        with sqlite3.connect(self.path) as con:
            con.execute(
                '''
                    INSERT INTO todos (task, category) VALUES
                    (?,?)
                ''',
                (task, category)
            )
            con.commit()

    def delete_todo(self, todo_id: int):
        with sqlite3.connect(self.path) as con:
            con.execute(
                'DELETE FROM todos WHERE id=(?)',
                (todo_id,)
            )

    def edit_todo(self, todo_id: int, task: str, category: str):
        with sqlite3.connect(self.path) as con:
            con.execute(
                '''UPDATE todos SET task=?, category=? WHERE id=?''',
                (task, category, todo_id)
            )

    def get_todo(self, todo_id: int):
        with sqlite3.connect(self.path) as con:
            cursor = con.cursor()
            result = cursor.execute(
                'SELECT * FROM todos WHERE id=(?)', (todo_id,)
            )
            return result.fetchone()