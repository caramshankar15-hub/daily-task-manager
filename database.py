import sqlite3

class DatabaseManager:
    def __init__(self, db_name='task_manager.db'):
        self.connection = sqlite3.connect(db_name)
        self.cursor = self.connection.cursor()
        self.create_tables()

    def create_tables(self):
        self.cursor.execute('''CREATE TABLE IF NOT EXISTS clients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE
        )''')

        self.cursor.execute('''CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            client_id INTEGER,
            description TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'pending',
            FOREIGN KEY (client_id) REFERENCES clients (id)
        )''')

        self.cursor.execute('''CREATE TABLE IF NOT EXISTS billing (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            client_id INTEGER,
            amount REAL NOT NULL,
            due_date TEXT NOT NULL,
            FOREIGN KEY (client_id) REFERENCES clients (id)
        )''')

        self.cursor.execute('''CREATE TABLE IF NOT EXISTS team_members (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            role TEXT NOT NULL
        )''')

        self.connection.commit()

    def add_client(self, name, email):
        self.cursor.execute('INSERT INTO clients (name, email) VALUES (?, ?)', (name, email))
        self.connection.commit()

    def add_task(self, client_id, description, status='pending'):
        self.cursor.execute('INSERT INTO tasks (client_id, description, status) VALUES (?, ?, ?)', (client_id, description, status))
        self.connection.commit()

    def add_billing(self, client_id, amount, due_date):
        self.cursor.execute('INSERT INTO billing (client_id, amount, due_date) VALUES (?, ?, ?)', (client_id, amount, due_date))
        self.connection.commit()

    def add_team_member(self, name, role):
        self.cursor.execute('INSERT INTO team_members (name, role) VALUES (?, ?)', (name, role))
        self.connection.commit()

    def close(self):
        self.connection.close()  

if __name__ == '__main__':
    db = DatabaseManager()
    db.add_client('Alice Johnson', 'alice@example.com')
    db.add_task(1, 'Complete project report')
    db.add_billing(1, 100.0, '2026-03-01')
    db.add_team_member('John Doe', 'Developer')
    db.close()