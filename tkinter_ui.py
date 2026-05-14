import tkinter as tk
from tkinter import messagebox
from pathlib import Path
import os


root = tk.Tk()

root.title("File Handling System")

root.geometry("500x500")


# FILE NAME
tk.Label(root, text="File Name").pack()

file_entry = tk.Entry(root, width=40)

file_entry.pack()


# CONTENT
tk.Label(root, text="Content").pack()

content_text = tk.Text(root, height=10, width=40)

content_text.pack()


# CREATE FILE
def create_file():

    file_name = file_entry.get()

    content = content_text.get("1.0", tk.END)

    p = Path(file_name)

    if p.exists():

        messagebox.showerror("Error", "File already exists!")

    else:

        with open(file_name, 'w') as file:
            file.write(content)

        messagebox.showinfo("Success", "File created successfully!")


# READ FILE
def read_file():

    file_name = file_entry.get()

    p = Path(file_name)

    if p.exists():

        with open(file_name, 'r') as file:

            data = file.read()

            content_text.delete("1.0", tk.END)

            content_text.insert(tk.END, data)

    else:

        messagebox.showerror("Error", "File not found!")


# UPDATE FILE
def update_file():

    file_name = file_entry.get()

    content = content_text.get("1.0", tk.END)

    p = Path(file_name)

    if p.exists():

        with open(file_name, 'w') as file:
            file.write(content)

        messagebox.showinfo("Success", "File updated!")

    else:

        messagebox.showerror("Error", "File not found!")


# DELETE FILE
def delete_file():

    file_name = file_entry.get()

    p = Path(file_name)

    if p.exists():

        os.remove(p)

        messagebox.showinfo("Success", "File deleted!")

    else:

        messagebox.showerror("Error", "File not found!")


# BUTTONS
tk.Button(root, text="Create File", command=create_file).pack(pady=5)

tk.Button(root, text="Read File", command=read_file).pack(pady=5)

tk.Button(root, text="Update File", command=update_file).pack(pady=5)

tk.Button(root, text="Delete File", command=delete_file).pack(pady=5)


root.mainloop()