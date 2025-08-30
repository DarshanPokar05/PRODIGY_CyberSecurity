import tkinter as tk
from tkinter import messagebox

def encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char
    return result

def decrypt(text, shift):
    return encrypt(text, -shift)

def process_text():
    text = message_entry.get("1.0", tk.END).strip()
    try:
        shift = int(shift_entry.get())
    except ValueError:
        messagebox.showerror("Invalid Input", "Shift value must be an integer.")
        return

    if var.get() == 1:
        result = encrypt(text, shift)
    else:
        result = decrypt(text, shift)

    output_entry.config(state='normal')
    output_entry.delete("1.0", tk.END)
    output_entry.insert(tk.END, result)
    output_entry.config(state='disabled')

root = tk.Tk()
root.title("Caesar Cipher GUI")
root.geometry("400x400")
root.resizable(False, False)

tk.Label(root, text="Enter your message:").pack(pady=5)
message_entry = tk.Text(root, height=5, width=40)
message_entry.pack()

tk.Label(root, text="Enter shift value:").pack(pady=5)
shift_entry = tk.Entry(root)
shift_entry.pack()

var = tk.IntVar(value=1)
tk.Radiobutton(root, text="Encrypt", variable=var, value=1).pack()
tk.Radiobutton(root, text="Decrypt", variable=var, value=2).pack()

tk.Button(root, text="Process", command=process_text).pack(pady=10)

tk.Label(root, text="Result:").pack()
output_entry = tk.Text(root, height=5, width=40, state='disabled')
output_entry.pack()

root.mainloop()
