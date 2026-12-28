import tkinter as tk
from datetime import datetime
from src.core.database import connect_to_db

def save_user(username, email, dob):
    connection = connect_to_db()
    cursor = connection.cursor()

    query = "INSERT INTO users (username, email, dob) VALUES (%s, %s, %s)"
    dob_value = datetime.strptime(dob.get(), "%d-%m-%Y").date()
    cursor.execute(query, (username.get(), email.get(), dob_value))
    connection.commit()

def add_new_user(root):
    # name
    tk.Label(root, text="Korisnicko ime:").pack(pady=(30, 5))
    user_entry = tk.Entry(root, width=30)
    user_entry.pack(pady=(0, 10))

    #email
    tk.Label(root, text="E-mail:").pack(pady=(30, 5))
    email_entry = tk.Entry(root, width=30)
    email_entry.pack(pady=(0, 10))

    # date of birth
    tk.Label(root, text="Datum rodenja:", font=("Arial", 14)).pack(pady=(30, 5))
    dob_entry = tk.Entry(root, width=30)
    dob_entry.pack(pady=(0, 10))

    tk.Button(root,
              text="Dodaj korisnika",
              font=("Arial", 16),
              command=lambda: save_user(user_entry, email_entry, dob_entry)
    ).pack()