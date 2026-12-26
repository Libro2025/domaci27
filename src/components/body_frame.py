import tkinter as tk

def show_body_frame(root):
    content = tk.Frame(root, bg='#fff')
    content.pack(side='left', fill='both', expand=True)
    return content