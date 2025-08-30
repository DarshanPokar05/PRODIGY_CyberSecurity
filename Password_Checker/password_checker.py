import tkinter as tk
from tkinter import messagebox
import re
import math

# Estimated guesses per second (for a powerful cracking setup)
GUESSES_PER_SECOND = 1e10


def calculate_crack_time(password):
    charset = 0
    if re.search(r"[a-z]", password): charset += 26
    if re.search(r"[A-Z]", password): charset += 26
    if re.search(r"[0-9]", password): charset += 10
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password): charset += 32  # typical special char range

    if charset == 0:
        return "Too weak to estimate."

    combinations = charset ** len(password)
    seconds = combinations / GUESSES_PER_SECOND

    # Convert time to human-readable format
    if seconds < 60:
        return f"{int(seconds)} seconds"
    elif seconds < 3600:
        return f"{int(seconds // 60)} minutes"
    elif seconds < 86400:
        return f"{int(seconds // 3600)} hours"
    elif seconds < 31536000:
        return f"{int(seconds // 86400)} days"
    else:
        years = seconds / 31536000
        return f"{years:.2f} years"


def check_strength(password):
    feedback = []
    strength = 0

    # Criteria checks
    if len(password) >= 8:
        strength += 1
    else:
        feedback.append("Use at least 8 characters.")

    if re.search(r"[A-Z]", password):
        strength += 1
    else:
        feedback.append("Add uppercase letters.")

    if re.search(r"[a-z]", password):
        strength += 1
    else:
        feedback.append("Add lowercase letters.")

    if re.search(r"[0-9]", password):
        strength += 1
    else:
        feedback.append("Include digits.")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        strength += 1
    else:
        feedback.append("Use special characters.")

    if strength == 5:
        return "Strong", "Your password is strong!", calculate_crack_time(password)
    elif strength >= 3:
        return "Moderate", "\n".join(feedback), calculate_crack_time(password)
    else:
        return "Weak", "\n".join(feedback), calculate_crack_time(password)


# GUI Logic
def assess_password():
    pwd = entry.get()
    if not pwd:
        messagebox.showwarning("Input Error", "Please enter a password.")
        return

    level, suggestions, crack_time = check_strength(pwd)
    result_label.config(text=f"Strength: {level}", fg={"Weak": "red", "Moderate": "orange", "Strong": "green"}[level])

    feedback_text.config(state='normal')
    feedback_text.delete("1.0", tk.END)
    feedback_text.insert(tk.END, suggestions + f"\n\nEstimated Crack Time: {crack_time}")
    feedback_text.config(state='disabled')


# GUI Setup
root = tk.Tk()
root.title("Password Strength Checker")
root.geometry("450x350")

tk.Label(root, text="Enter Password:", font=('Arial', 12)).pack(pady=10)
entry = tk.Entry(root,  width=35, font=('Arial', 12))
entry.pack(pady=5)

tk.Button(root, text="Check Strength", command=assess_password, font=('Arial', 12)).pack(pady=10)

result_label = tk.Label(root, text="", font=('Arial', 14, 'bold'))
result_label.pack(pady=5)

tk.Label(root, text="Feedback:", font=('Arial', 12)).pack(pady=5)
feedback_text = tk.Text(root, height=8, width=50, wrap='word', font=('Arial', 10))
feedback_text.pack(pady=5)
feedback_text.config(state='disabled')

root.mainloop()
