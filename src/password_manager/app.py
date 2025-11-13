import tkinter as tk
from tkinter import ttk, messagebox
from .storage import TextStorage


class App:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Password Manager (TXT)")
        self.storage = TextStorage("data/passwords.txt")
        self.editing_index = None  # Track if we're editing an entry

        self._build_form()
        self._build_table()
        self.refresh_table()

    def _build_form(self) -> None:
        frm = ttk.Frame(self.root, padding=10)
        frm.grid(row=0, column=0, sticky="ew")
        frm.columnconfigure(1, weight=1)

        ttk.Label(frm, text="Site").grid(row=0, column=0, sticky="w", padx=(0, 8))
        self.site_var = tk.StringVar()
        ttk.Entry(frm, textvariable=self.site_var, width=32).grid(row=0, column=1, sticky="ew")

        ttk.Label(frm, text="Username").grid(row=1, column=0, sticky="w", padx=(0, 8))
        self.user_var = tk.StringVar()
        ttk.Entry(frm, textvariable=self.user_var, width=32).grid(row=1, column=1, sticky="ew")

        ttk.Label(frm, text="Password").grid(row=2, column=0, sticky="w", padx=(0, 8))
        self.pass_var = tk.StringVar()
        self.pass_entry = ttk.Entry(frm, textvariable=self.pass_var, show="*", width=32)
        self.pass_entry.grid(row=2, column=1, sticky="ew")

        # Show/Hide password toggle
        self.show_pass_var = tk.BooleanVar(value=False)
        ttk.Checkbutton(frm, text="Show", variable=self.show_pass_var, command=self.toggle_password).grid(row=2, column=2, padx=(8, 0))

        btns = ttk.Frame(frm)
        btns.grid(row=0, column=3, rowspan=3, padx=(12, 0))
        self.add_btn = ttk.Button(btns, text="Add", command=self.on_add)
        self.add_btn.grid(row=0, column=0, sticky="ew")
        ttk.Button(btns, text="Refresh", command=self.refresh_table).grid(row=1, column=0, sticky="ew", pady=(6, 0))
        ttk.Button(btns, text="Clear", command=self.clear_form).grid(row=2, column=0, sticky="ew", pady=(6, 0))

    def _build_table(self) -> None:
        table_frame = ttk.Frame(self.root, padding=(10, 0, 10, 10))
        table_frame.grid(row=1, column=0, sticky="nsew")
        self.root.rowconfigure(1, weight=1)
        self.root.columnconfigure(0, weight=1)

        cols = ("site", "username", "password")
        self.tree = ttk.Treeview(table_frame, columns=cols, show="headings", height=12)
        for c in cols:
            self.tree.heading(c, text=c.title())
            self.tree.column(c, width=150, anchor="w")
        self.tree.grid(row=0, column=0, sticky="nsew")
        self.tree.bind("<Double-Button-1>", self.on_double_click)

        vsb = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=vsb.set)
        vsb.grid(row=0, column=1, sticky="ns")

        # Action buttons frame below table
        action_frame = ttk.Frame(table_frame)
        action_frame.grid(row=1, column=0, columnspan=2, sticky="ew", pady=(8, 0))
        ttk.Button(action_frame, text="Edit Selected", command=self.on_edit).pack(side="left", padx=(0, 6))
        ttk.Button(action_frame, text="Delete Selected", command=self.on_delete).pack(side="left")

        table_frame.rowconfigure(0, weight=1)
        table_frame.columnconfigure(0, weight=1)

    def refresh_table(self) -> None:
        for i in self.tree.get_children():
            self.tree.delete(i)
        for entry in self.storage.list_entries():
            self.tree.insert("", tk.END, values=(entry.get("site", ""), entry.get("username", ""), entry.get("password", "")))

    def toggle_password(self) -> None:
        """Toggle password visibility."""
        if self.show_pass_var.get():
            self.pass_entry.config(show="")
        else:
            self.pass_entry.config(show="*")

    def clear_form(self) -> None:
        """Clear form fields and reset editing mode."""
        self.site_var.set("")
        self.user_var.set("")
        self.pass_var.set("")
        self.editing_index = None
        self.add_btn.config(text="Add")

    def on_add(self) -> None:
        site = self.site_var.get().strip()
        user = self.user_var.get().strip()
        pwd = self.pass_var.get().strip()
        if not site or not user or not pwd:
            messagebox.showwarning("Missing data", "Please fill out site, username, and password.")
            return
        
        if self.editing_index is not None:
            # Update existing entry
            self.storage.update_entry(self.editing_index, site, user, pwd)
            self.editing_index = None
            self.add_btn.config(text="Add")
        else:
            # Add new entry
            self.storage.add_entry(site, user, pwd)
        
        self.clear_form()
        self.refresh_table()

    def on_edit(self) -> None:
        """Load selected entry into form for editing."""
        selection = self.tree.selection()
        if not selection:
            messagebox.showinfo("No selection", "Please select an entry to edit.")
            return
        
        # Get the index of the selected item
        item = selection[0]
        index = self.tree.index(item)
        
        # Get the values and populate form
        values = self.tree.item(item, "values")
        self.site_var.set(values[0])
        self.user_var.set(values[1])
        self.pass_var.set(values[2])
        
        # Set editing mode
        self.editing_index = index
        self.add_btn.config(text="Update")

    def on_delete(self) -> None:
        """Delete the selected entry."""
        selection = self.tree.selection()
        if not selection:
            messagebox.showinfo("No selection", "Please select an entry to delete.")
            return
        
        item = selection[0]
        values = self.tree.item(item, "values")
        
        # Confirm deletion
        if messagebox.askyesno("Confirm Delete", f"Delete entry for '{values[0]}'?"):
            index = self.tree.index(item)
            self.storage.delete_entry(index)
            self.clear_form()
            self.refresh_table()

    def on_double_click(self, event) -> None:
        """Handle double-click on table row to edit."""
        self.on_edit()


def main() -> None:
    root = tk.Tk()
    App(root)
    root.mainloop()
