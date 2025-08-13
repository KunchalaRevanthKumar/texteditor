import tkinter as tk
from tkinter import filedialog, messagebox
import os

# ----------------------
# Functions
# ----------------------

def open_file():
    file_path = filedialog.askopenfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt"), ("Python Files", "*.py"), ("All Files", "*.*")]
    )
    if file_path:
        try:
            text_area.delete(1.0, tk.END)
            with open(file_path, "r", encoding="utf-8") as file:
                text_area.insert(tk.END, file.read())
            root.title(f"Simple Code Editor - {os.path.basename(file_path)}")
        except Exception as e:
            messagebox.showerror("Error", f"Could not open file: {e}")

def save_file():
    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt"), ("Python Files", "*.py"), ("All Files", "*.*")]
    )
    if file_path:
        try:
            with open(file_path, "w", encoding="utf-8") as file:
                file.write(text_area.get(1.0, tk.END))
            root.title(f"Simple Code Editor - {os.path.basename(file_path)}")
        except Exception as e:
            messagebox.showerror("Error", f"Could not save file: {e}")

def highlight_current_line():
    text_area.tag_remove("current_line", 1.0, tk.END)
    text_area.tag_add("current_line", "insert linestart", "insert lineend+1c")
    text_area.tag_configure("current_line", background="#e8f4fa")
    root.after(100, highlight_current_line)

def exit_editor():
    if messagebox.askokcancel("Quit", "Do you really want to quit?"):
        root.destroy()

# ----------------------
# Main Window Setup
# ----------------------
root = tk.Tk()
root.title("Simple Code Editor")
root.geometry("800x500")

# Text Area + Scrollbar
text_area = tk.Text(root, wrap="none", undo=True)
text_area.pack(fill=tk.BOTH, expand=1)

scrollbar_y = tk.Scrollbar(text_area, orient=tk.VERTICAL, command=text_area.yview)
scrollbar_y.pack(side=tk.RIGHT, fill=tk.Y)
text_area.config(yscrollcommand=scrollbar_y.set)

scrollbar_x = tk.Scrollbar(text_area, orient=tk.HORIZONTAL, command=text_area.xview)
scrollbar_x.pack(side=tk.BOTTOM, fill=tk.X)
text_area.config(xscrollcommand=scrollbar_x.set)

# Menu Bar
menu_bar = tk.Menu(root)
file_menu = tk.Menu(menu_bar, tearoff=0)
file_menu.add_command(label="Open", command=open_file)
file_menu.add_command(label="Save", command=save_file)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=exit_editor)
menu_bar.add_cascade(label="File", menu=file_menu)

edit_menu = tk.Menu(menu_bar, tearoff=0)
edit_menu.add_command(label="Undo", command=text_area.edit_undo)
edit_menu.add_command(label="Redo", command=text_area.edit_redo)
edit_menu.add_separator()
edit_menu.add_command(label="Cut", command=lambda: root.focus_get().event_generate('<<Cut>>'))
edit_menu.add_command(label="Copy", command=lambda: root.focus_get().event_generate('<<Copy>>'))
edit_menu.add_command(label="Paste", command=lambda: root.focus_get().event_generate('<<Paste>>'))
menu_bar.add_cascade(label="Edit", menu=edit_menu)

root.config(menu=menu_bar)

# Start line highlight
highlight_current_line()

root.protocol("WM_DELETE_WINDOW", exit_editor)
root.mainloop()