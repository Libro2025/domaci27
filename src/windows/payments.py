import tkinter as tk
from src.core.database import connect_to_db

def show_payment_window(root):

    listbox = tk.Listbox(root, width=60, font=("Arial", 14))
    listbox.pack(side='left', fill='y', padx=20, pady=20)

    connection = connect_to_db()
    cursor = connection.cursor()

    query = """
        SELECT u.username, p.amount, p.created_at
        FROM payments p
        JOIN users u ON u.id = p.user_id
        ORDER BY p.created_at DESC
    """
    cursor.execute(query)

    for row in cursor.fetchall():
        date = row['created_at'].strftime('%d.%m.%Y %H:%M')
        listbox.insert(tk.END, f"{row['username']} | {row['amount']} € | {date}")
