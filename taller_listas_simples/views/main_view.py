import tkinter as tk
from tkinter import ttk, messagebox
from controllers.task_controller import TaskController


C = {
    "bg":          "#f5f5f5",
    "surface":     "#ffffff",
    "surface_2":   "#efefef",
    "border":      "#e0e0e0",
    "border_dark": "#cccccc",
    "text":        "#1a1a1a",
    "text_sub":    "#666666",
    "text_hint":   "#999999",
    "accent":      "#424242",
    "accent_soft": "#eeeeee",
    "danger":      "#b00020",
    "success":     "#2e7d32",
}

PRIORITY_DOT = {
    "Critica": "#c62828",
    "Alta":    "#e65100",
    "Media":   "#1565c0",
    "Baja":    "#9e9e9e",
}

FONT_TITLE = ("Segoe UI", 13, "bold")
FONT_SUB   = ("Segoe UI", 9)
FONT_LABEL = ("Segoe UI", 10)
FONT_STAT  = ("Segoe UI", 22, "bold")
FONT_BTN   = ("Segoe UI", 10)


class MainView:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.controller = TaskController()

        self._configure_root()
        self._apply_styles()
        self._build_sidebar()
        self._build_content()
        self.refresh_task_list()

    def _configure_root(self):
        self.root.title("22Clothes")
        self.root.geometry("1024x768")
        self.root.resizable(False, False)
        self.root.configure(bg=C["bg"])

    def _apply_styles(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Custom.Treeview",
            background=C["surface"],
            foreground=C["text"],
            fieldbackground=C["surface"],
            rowheight=36,
            font=FONT_LABEL,
            borderwidth=0,
            relief="flat",
        )
        style.configure(
            "Custom.Treeview.Heading",
            background=C["surface_2"],
            foreground=C["text_sub"],
            font=("Segoe UI", 9, "bold"),
            borderwidth=0,
            relief="flat",
            padding=(8, 6),
        )
        style.map(
            "Custom.Treeview",
            background=[("selected", C["accent_soft"])],
            foreground=[("selected", C["text"])],
        )
        style.configure(
            "Ghost.TCombobox",
            fieldbackground=C["surface_2"],
            background=C["surface_2"],
            foreground=C["text"],
            arrowcolor=C["text_sub"],
            borderwidth=0,
            relief="flat",
        )
        style.map("Ghost.TCombobox",
                  fieldbackground=[("readonly", C["surface_2"])])

    def _build_sidebar(self):
        sidebar = tk.Frame(self.root, bg=C["surface"], width=220)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        tk.Frame(sidebar, bg=C["border"], width=1).pack(side="right", fill="y")

        inner = tk.Frame(sidebar, bg=C["surface"])
        inner.pack(fill="both", expand=True, padx=24, pady=28)

        tk.Label(
            inner, text="22Clothes",
            bg=C["surface"], fg=C["text"],
            font=("Segoe UI", 20, "bold"),
            justify="left", anchor="w",
        ).pack(anchor="w")

        tk.Label(
            inner, text="Ropa Exclusiva",
            bg=C["surface"], fg=C["text_hint"],
            font=FONT_SUB, justify="left", anchor="w",
        ).pack(anchor="w", pady=(4, 28))

        tk.Frame(inner, bg=C["border"], height=1).pack(fill="x", pady=(0, 24))

        tk.Label(inner, text="ESTADISTICAS",
                 bg=C["surface"], fg=C["text_hint"],
                 font=("Segoe UI", 8, "bold")).pack(anchor="w", pady=(0, 12))

        self.lbl_total   = self._stat_block(inner, "Total de tareas", C["text"])
        self.lbl_pending = self._stat_block(inner, "Pendientes",       C["accent"])
        self.lbl_done    = self._stat_block(inner, "Completadas",      C["success"])

        tk.Frame(inner, bg=C["border"], height=1).pack(fill="x", pady=24)

        tk.Label(inner, text="PRIORIDAD",
                 bg=C["surface"], fg=C["text_hint"],
                 font=("Segoe UI", 8, "bold")).pack(anchor="w", pady=(0, 10))

        for label, color in PRIORITY_DOT.items():
            row = tk.Frame(inner, bg=C["surface"])
            row.pack(anchor="w", pady=3)
            dot = tk.Canvas(row, width=8, height=8,
                            bg=C["surface"], highlightthickness=0)
            dot.pack(side="left")
            dot.create_oval(0, 0, 8, 8, fill=color, outline="")
            tk.Label(row, text=label, bg=C["surface"],
                     fg=C["text_sub"], font=FONT_SUB).pack(side="left", padx=8)

    def _stat_block(self, parent, label: str, color: str) -> tk.Label:
        block = tk.Frame(parent, bg=C["surface"])
        block.pack(anchor="w", pady=(0, 14), fill="x")
        num = tk.Label(block, text="0", bg=C["surface"],
                       fg=color, font=FONT_STAT)
        num.pack(anchor="w")
        tk.Label(block, text=label, bg=C["surface"],
                 fg=C["text_hint"], font=FONT_SUB).pack(anchor="w")
        return num

    def _build_content(self):
        content = tk.Frame(self.root, bg=C["bg"])
        content.pack(side="left", fill="both", expand=True)
        self._build_toolbar(content)
        self._build_table(content)
        self._build_form(content)

    def _build_toolbar(self, parent):
        bar = tk.Frame(parent, bg=C["bg"])
        bar.pack(fill="x", padx=24, pady=(24, 12))

        tk.Label(bar, text="Tareas de 22Clothes",
                 bg=C["bg"], fg=C["text"],
                 font=FONT_TITLE).pack(side="left")

        btn_frame = tk.Frame(bar, bg=C["bg"])
        btn_frame.pack(side="right")

        self._outline_btn(btn_frame, "Marcar completada",
                          C["success"], self._on_complete).pack(side="left", padx=(0, 8))
        self._outline_btn(btn_frame, "Eliminar",
                          C["danger"], self._on_delete).pack(side="left")

    def _outline_btn(self, parent, text: str, fg: str, cmd) -> tk.Button:
        return tk.Button(
            parent, text=text,
            bg=C["surface"], fg=fg,
            activebackground=C["surface_2"],
            activeforeground=fg,
            relief="flat", font=FONT_BTN,
            cursor="hand2", padx=14, pady=6,
            highlightbackground=C["border_dark"],
            highlightthickness=1,
            command=cmd,
        )

    def _build_table(self, parent):
        wrapper = tk.Frame(parent, bg=C["surface"],
                           highlightbackground=C["border"],
                           highlightthickness=1)
        wrapper.pack(fill="both", expand=True, padx=24, pady=(0, 12))

        self.tree = ttk.Treeview(
            wrapper,
            columns=("prioridad", "tarea", "estado"),
            show="headings",
            height=13,
            style="Custom.Treeview",
        )
        self.tree.heading("prioridad", text="Prioridad")
        self.tree.heading("tarea",     text="Tarea de ropa")
        self.tree.heading("estado",    text="Estado")
        self.tree.column("prioridad", width=90,  anchor="center", stretch=False)
        self.tree.column("tarea",     width=550, anchor="w")
        self.tree.column("estado",    width=110, anchor="center", stretch=False)

        sb = ttk.Scrollbar(wrapper, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=sb.set)
        self.tree.pack(side="left", fill="both", expand=True)
        sb.pack(side="right", fill="y")

    def _build_form(self, parent):
        form = tk.Frame(parent, bg=C["surface"],
                        highlightbackground=C["border"],
                        highlightthickness=1)
        form.pack(fill="x", padx=24, pady=(0, 24))

        inner = tk.Frame(form, bg=C["surface"])
        inner.pack(fill="x", padx=20, pady=16)

        tk.Label(inner, text="NUEVA TAREA DE ROPA",
                 bg=C["surface"], fg=C["text_hint"],
                 font=("Segoe UI", 8, "bold")).pack(anchor="w", pady=(0, 10))

        fields = tk.Frame(inner, bg=C["surface"])
        fields.pack(fill="x")

        tk.Label(fields, text="Descripcion", bg=C["surface"],
                 fg=C["text_sub"], font=FONT_SUB).grid(row=0, column=0, sticky="w")
        tk.Label(fields, text="Prioridad", bg=C["surface"],
                 fg=C["text_sub"], font=FONT_SUB).grid(row=0, column=1, sticky="w", padx=(12, 0))

        entry_wrap = tk.Frame(fields, bg=C["border_dark"])
        entry_wrap.grid(row=1, column=0, sticky="ew", pady=(4, 0))

        self.entry_title = tk.Entry(
            entry_wrap, bg=C["surface_2"], fg=C["text"],
            insertbackground=C["text"],
            relief="flat", font=FONT_LABEL, width=40,
        )
        self.entry_title.pack(ipady=7, padx=1, pady=1)

        self.combo_priority = ttk.Combobox(
            fields,
            values=["Critica", "Alta", "Media", "Baja"],
            state="readonly", width=13,
            font=FONT_LABEL, style="Ghost.TCombobox",
        )
        self.combo_priority.current(2)
        self.combo_priority.grid(row=1, column=1, sticky="w",
                                 padx=(12, 12), pady=(4, 0), ipady=4)

        tk.Button(
            fields, text="Agregar tarea",
            bg=C["accent"], fg="#ffffff",
            activebackground="#616161", activeforeground="#ffffff",
            relief="flat", font=("Segoe UI", 10, "bold"),
            cursor="hand2", padx=16, pady=7,
            command=self._on_add,
        ).grid(row=1, column=2, sticky="w", pady=(4, 0))

        fields.columnconfigure(0, weight=1)
        self.root.bind("<Return>", lambda e: self._on_add())

    def refresh_task_list(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

        for task in self.controller.get_all_tasks():
            color = PRIORITY_DOT.get(task.priority, C["text_hint"])
            tag_p = f"p_{task.priority}"
            self.tree.insert("", "end",
                             values=(task.priority, task.title, task.status),
                             tags=(tag_p, task.status))
            self.tree.tag_configure(tag_p, foreground=color)
            self.tree.tag_configure("Completada", foreground=C["text_hint"])

        stats = self.controller.get_stats()
        self.lbl_total.config(text=str(stats["total"]))
        self.lbl_pending.config(text=str(stats["pendientes"]))
        self.lbl_done.config(text=str(stats["completadas"]))

    def _selected_title(self) -> str | None:
        sel = self.tree.selection()
        if not sel:
            messagebox.showwarning("Sin seleccion", "Selecciona una tarea de la lista.")
            return None
        return self.tree.item(sel[0], "values")[1]

    def _on_add(self):
        ok, msg = self.controller.add_task(
            self.entry_title.get(), self.combo_priority.get()
        )
        if ok:
            self.entry_title.delete(0, tk.END)
            self.refresh_task_list()
        else:
            messagebox.showerror("Error", msg)

    def _on_complete(self):
        title = self._selected_title()
        if title:
            ok, msg = self.controller.complete_task(title)
            if ok:
                self.refresh_task_list()
            else:
                messagebox.showerror("Error", msg)

    def _on_delete(self):
        title = self._selected_title()
        if title:
            if messagebox.askyesno("Confirmar", f"Eliminar:\n\n\"{title}\""):
                ok, msg = self.controller.delete_task(title)
                if ok:
                    self.refresh_task_list()
                else:
                    messagebox.showerror("Error", msg)

