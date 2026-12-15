import os
import tkinter as tk
from tkinter import filedialog, messagebox

APP_NAME = "shubhiii"
FILE_TYPES = [("Text files", "*.txt"), ("All files", "*.*")]


class TextEditor:
    def __init__(self, root):
        self.root = root
        self.filepath = None      # path of the currently open file, or None
        self.modified = False     # True when there are unsaved changes

        root.geometry("800x600")
        root.protocol("WM_DELETE_WINDOW", self.exit_app)

        # Text area with a scrollbar
        frame = tk.Frame(root)
        frame.pack(expand=True, fill=tk.BOTH)

        scrollbar = tk.Scrollbar(frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.text = tk.Text(
            frame,
            wrap=tk.WORD,
            font=("Helvetica", 18),
            undo=True,
            yscrollcommand=scrollbar.set,
        )
        self.text.pack(side=tk.LEFT, expand=True, fill=tk.BOTH)
        scrollbar.config(command=self.text.yview)

        # Fires whenever the text changes, so we can track unsaved edits
        self.text.bind("<<Modified>>", self.on_modified)

        self.create_menu()
        self.create_shortcuts()
        self.update_title()

    # ---------- Menu and shortcuts ----------

    def create_menu(self):
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)

        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="New", accelerator="Ctrl+N", command=self.new_file)
        file_menu.add_command(label="Open", accelerator="Ctrl+O", command=self.open_file)
        file_menu.add_command(label="Save", accelerator="Ctrl+S", command=self.save)
        file_menu.add_command(label="Save As", command=self.save_as)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", accelerator="Ctrl+Q", command=self.exit_app)
        menubar.add_cascade(label="File", menu=file_menu)

    def create_shortcuts(self):
        self.root.bind("<Control-n>", lambda e: self.new_file())
        self.root.bind("<Control-o>", lambda e: self.open_file())
        self.root.bind("<Control-s>", lambda e: self.save())
        self.root.bind("<Control-q>", lambda e: self.exit_app())

    # ---------- Unsaved-change tracking ----------

    def on_modified(self, event=None):
        if self.text.edit_modified():
            self.modified = True
            self.update_title()
            self.text.edit_modified(False)

    def update_title(self):
        name = os.path.basename(self.filepath) if self.filepath else "Untitled"
        star = "*" if self.modified else ""
        self.root.title(f"{star}{name} - {APP_NAME}")

    def confirm_discard(self):
        """Ask before throwing away unsaved work. Returns True if it's safe to continue."""
        if not self.modified:
            return True
        answer = messagebox.askyesnocancel(
            "Unsaved changes",
            "You have unsaved changes. Save them first?",
        )
        if answer is None:      # Cancel
            return False
        if answer:              # Yes
            return self.save()
        return True             # No: discard changes

    # ---------- File actions ----------

    def new_file(self):
        if not self.confirm_discard():
            return
        self.text.delete("1.0", tk.END)
        self.filepath = None
        self.modified = False
        self.update_title()

    def open_file(self):
        if not self.confirm_discard():
            return
        path = filedialog.askopenfilename(filetypes=FILE_TYPES)
        if not path:
            return
        try:
            with open(path, "r", encoding="utf-8") as file:
                content = file.read()
        except (OSError, UnicodeDecodeError) as error:
            messagebox.showerror("Error", f"Could not open file:\n{error}")
            return

        self.text.delete("1.0", tk.END)
        self.text.insert("1.0", content)
        self.filepath = path
        self.modified = False
        self.text.edit_modified(False)
        self.text.edit_reset()   # clear undo history so Ctrl+Z can't wipe the file
        self.update_title()

    def save(self):
        if self.filepath is None:
            return self.save_as()
        return self.write_file(self.filepath)

    def save_as(self):
        path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=FILE_TYPES,
        )
        if not path:
            return False
        self.filepath = path
        return self.write_file(path)

    def write_file(self, path):
        content = self.text.get("1.0", "end-1c")   # "end-1c" drops the extra trailing newline
        try:
            with open(path, "w", encoding="utf-8") as file:
                file.write(content)
        except OSError as error:
            messagebox.showerror("Error", f"Could not save file:\n{error}")
            return False

        self.modified = False
        self.text.edit_modified(False)
        self.update_title()
        messagebox.showinfo("Info", "File saved successfully!")
        return True

    def exit_app(self):
        if self.confirm_discard():
            self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    TextEditor(root)
    root.mainloop()