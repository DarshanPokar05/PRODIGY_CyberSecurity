import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import os

def encrypt_decrypt_image(input_path, output_path, key):
    image = Image.open(input_path)
    pixels = image.load()

    for i in range(image.width):
        for j in range(image.height):
            r, g, b = pixels[i, j]
            pixels[i, j] = (r ^ key, g ^ key, b ^ key)

    image.save(output_path)

def browse_image():
    file_path = filedialog.askopenfilename(
        filetypes=[("Image files", "*.png;*.jpg;*.jpeg;*.bmp")]
    )
    if file_path:
        entry_input.delete(0, tk.END)
        entry_input.insert(0, file_path)

def encrypt_image():
    process_image(encrypt=True)

def decrypt_image():
    process_image(encrypt=False)

def process_image(encrypt=True):
    input_path = entry_input.get().strip()
    key_str = entry_key.get().strip()
    action = "Encryption" if encrypt else "Decryption"

    if not os.path.exists(input_path):
        messagebox.showerror("Error", "Input image file does not exist.")
        return

    if not key_str.isdigit():
        messagebox.showerror("Error", "Key must be a number between 0 and 255.")
        return

    key = int(key_str)
    if key < 0 or key > 255:
        messagebox.showerror("Error", "Key must be between 0 and 255.")
        return

    file_ext = os.path.splitext(input_path)[1]
    output_path = filedialog.asksaveasfilename(
        defaultextension=file_ext,
        filetypes=[("Image files", "*.png;*.jpg;*.jpeg;*.bmp")],
        title=f"Save {action.lower()}ed image as..."
    )
    if output_path:
        encrypt_decrypt_image(input_path, output_path, key)
        messagebox.showinfo("Success", f"{action} completed!\nSaved to:\n{output_path}")

# GUI Setup
root = tk.Tk()
root.title("Image Encryptor/Decryptor")
root.geometry("400x250")
root.resizable(True, True)

tk.Label(root, text="Image Path:").pack(pady=(10, 2))
frame_input = tk.Frame(root)
frame_input.pack()
entry_input = tk.Entry(frame_input, width=40)
entry_input.pack(side=tk.LEFT, padx=(0, 5))
tk.Button(frame_input, text="Browse", command=browse_image).pack(side=tk.LEFT)

tk.Label(root, text="Encryption Key (0-255):").pack(pady=(10, 2))
entry_key = tk.Entry(root, width=10)
entry_key.pack()

tk.Button(root, text="Encrypt Image", command=encrypt_image, width=20).pack(pady=10)
tk.Button(root, text="Decrypt Image", command=decrypt_image, width=20).pack()

tk.Label(root, text="© Your Tool | Simple XOR Method", fg="gray").pack(side=tk.BOTTOM, pady=10)

root.mainloop()
