import tkinter as tk
from src.core.database import connect_to_db

def show_users_window(root):
    users = tk.Listbox(root)
    users.pack(side='left', fill='y')

    connection = connect_to_db()
    cursor = connection.cursor()

    query = "SELECT username FROM users"
    cursor.execute(query)

    for row in cursor.fetchall():
        users.insert(tk.END, row['username'])