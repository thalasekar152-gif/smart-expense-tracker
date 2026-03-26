import pandas as pd
import matplotlib.pyplot as plt
import tkinter as tk
from tkinter import messagebox

# Data
data = pd.DataFrame(columns=["Date", "Category", "Amount"])


# Functions
def add_expense():
    global data
    date = entry_date.get()
    category = entry_category.get()
    
    try:
        amount = float(entry_amount.get())
    except:
        messagebox.showerror("Error", "Invalid Amount!")
        return
    
    new_data = pd.DataFrame([[date, category, amount]], columns=["Date", "Category", "Amount"])
    data = pd.concat([data, new_data], ignore_index=True)
    
    messagebox.showinfo("Success", "Expense Added!")
    clear_fields()

def show_expenses():
    text_area.delete("1.0", tk.END)
    text_area.insert(tk.END, str(data))

def save_data():
    data.to_csv("expenses.txt", index=False)
    messagebox.showinfo("Saved", "Data Saved!")
def load_data_on_start():
    global data
    try:
        data = pd.read_csv("expenses.txt")
    except FileNotFoundError:
        data = pd.DataFrame(columns=["Date", "Category", "Amount"])
def visualize():
    if data.empty:
        messagebox.showwarning("Warning", "No Data!")
        return
    
    category_sum = data.groupby("Category")["Amount"].sum()
    
    plt.figure(figsize=(6,6))
    category_sum.plot(kind='pie', autopct='%1.1f%%')
    plt.title("Expense Distribution")
    plt.ylabel("")
    plt.show()

def clear_fields():
    entry_date.delete(0, tk.END)
    entry_category.delete(0, tk.END)
    entry_amount.delete(0, tk.END)

# GUI Window
root = tk.Tk()
root.title("Smart Expense Tracker")
root.geometry("400x500")
root.configure(bg="#ADD8E6")
# Title
tk.Label(root, text="Expense Tracker", font=("Arial", 18, "bold"),
         bg="#2c3e50", fg="white").pack(pady=10)

# Frame for inputs
frame = tk.Frame(root, bg="#34495e", padx=20, pady=20)
frame.pack(pady=10)

# Date
tk.Label(frame, text="Date", bg="#34495e", fg="white").grid(row=0, column=0, sticky="w")
entry_date = tk.Entry(frame, width=25)
entry_date.grid(row=0, column=1, pady=5)

# Category
tk.Label(frame, text="Category", bg="#34495e", fg="white").grid(row=1, column=0, sticky="w")
entry_category = tk.Entry(frame, width=25)
entry_category.grid(row=1, column=1, pady=5)

# Amount
tk.Label(frame, text="Amount", bg="#34495e", fg="white").grid(row=2, column=0, sticky="w")
entry_amount = tk.Entry(frame, width=25)
entry_amount.grid(row=2, column=1, pady=5)

# Buttons
button_frame = tk.Frame(root)
button_frame.pack(pady=10)

# Buttons in one line
tk.Button(button_frame, text="Add Expense",bg="#27AE60", fg="white",command=add_expense).pack(side="left", padx=5)
tk.Button(button_frame, text="Show Expenses",bg="#2980B9", fg="white", command=show_expenses).pack(side="left", padx=5)
tk.Button(button_frame, text="Save Data", bg="#8E44AD", fg="white",command=save_data).pack(side="left", padx=5)
tk.Button(button_frame, text="Visualize",bg="#E67E22", fg="white", command=visualize).pack(side="left", padx=5)

# Text Area (Red background)
text_area = tk.Text(root, height=10, width=50, bg="red", fg="white")
text_area.pack(pady=20)
load_data_on_start()
show_expenses()
# Run App
root.mainloop()
