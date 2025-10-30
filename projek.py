from tkinter import *
from tkinter import filedialog, messagebox
import os

root = Tk()
root.geometry("350x250")
root.config(bg="skyblue")
root.title("Image Encryptor & Decryptor")

def process_image(mode):
    file = filedialog.askopenfile(
        initialdir=".",
        filetypes=(("Image files", "*.png;*.jpg;*.jpeg"), ("All files", "*.*"))
    )
    if file is None:
        return

    file_path = file.name
    try:
        key = int(entry_key.get(1.0, END).strip())
    except ValueError:
        messagebox.showerror("Invalid Key", "Please enter a valid integer key.")
        return

    with open(file_path, 'rb') as f:
        data = bytearray(f.read())

    for index in range(len(data)):
        data[index] ^= key

    file_dir, file_name = os.path.split(file_path)
    name, ext = os.path.splitext(file_name)

    if mode == "encrypt":
        out_path = os.path.join(file_dir, f"{name}_encrypted{ext}")
    else:
        out_path = os.path.join(file_dir, f"{name}_decrypted{ext}")

    with open(out_path, 'wb') as f:
        f.write(data)

    messagebox.showinfo("Success", f"Image {mode}ed and saved as:\n{out_path}")

# UI Elements
Label(root, text="Enter Encryption Key (number):", bg="skyblue").place(x=60, y=20)
entry_key = Text(root, height=1, width=20)
entry_key.place(x=60, y=50)
entry_key.insert(END, "123")

btn_encrypt = Button(root, text="Encrypt Image", command=lambda: process_image("encrypt"))
btn_encrypt.place(x=60, y=100)

btn_decrypt = Button(root, text="Decrypt Image", command=lambda: process_image("decrypt"))
btn_decrypt.place(x=180, y=100)

root.mainloop()
