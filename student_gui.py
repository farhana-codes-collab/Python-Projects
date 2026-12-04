
# GUI project

import tkinter as tk
from tkinter import messagebox
def add_students():
    name = name_entry.get()
    marks = int(marks_entry.get())
  
    messagebox.showinfo("Success" , f"student: {name}\nmarks:{marks}")
    

root = tk.Tk()
root.title("Student Management System")
root.geometry("500x400")


name_label = tk.Label(root , text = "Enter Student name:")
name_label.pack()
name_entry = tk.Entry(root)
name_entry.pack()


marks_label = tk.Label(root , text = "Enter Student marks;" )
marks_label.pack()
marks_entry= tk.Entry(root)
marks_entry.pack()

view_button = tk.Button(root, text= "add_Students" , command = add_students)
view_button.pack()

root.mainloop() 