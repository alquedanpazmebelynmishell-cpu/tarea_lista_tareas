import tkinter as tk
from tkinter import messagebox

class AppTareas:
    def __init__(self, root, gestor):
        self.root = root
        self.gestor = gestor
        self.root.title("Gestor de Tareas")

        # ===== ENTRADA =====
        self.input = tk.Entry(root, width=45)
        self.input.pack(pady=10)

        # Evento ENTER
        self.input.bind("<Return>", self.evento_agregar)

        # ===== LISTA =====
        self.lista = tk.Listbox(root, width=55)
        self.lista.pack(pady=10)

        # Evento doble clic
        self.lista.bind("<Double-1>", self.evento_completar)

        # ===== BOTONES =====
        tk.Button(root, text="Agregar", command=self.agregar).pack(pady=5)
        tk.Button(root, text="Completar", command=self.completar).pack(pady=5)
        tk.Button(root, text="Eliminar", command=self.eliminar).pack(pady=5)

    def agregar(self):
        texto = self.input.get().strip()

        if texto == "":
            messagebox.showwarning("Error", "Ingrese una tarea")
            return

        self.gestor.agregar_tarea(texto)
        self.actualizar()
        self.input.delete(0, tk.END)

    def evento_agregar(self, event):
        self.agregar()

    def completar(self):
        seleccion = self.lista.curselection()

        if not seleccion:
            messagebox.showwarning("Error", "Seleccione una tarea")
            return

        index = seleccion[0]
        tarea = self.gestor.listar_tareas()[index]

        self.gestor.completar_tarea(tarea.get_codigo())
        self.actualizar()

    def evento_completar(self, event):
        self.completar()

    def eliminar(self):
        seleccion = self.lista.curselection()

        if not seleccion:
            messagebox.showwarning("Error", "Seleccione una tarea")
            return

        index = seleccion[0]
        tarea = self.gestor.listar_tareas()[index]

        self.gestor.eliminar_tarea(tarea.get_codigo())
        self.actualizar()

    def actualizar(self):
        self.lista.delete(0, tk.END)

        for t in self.gestor.listar_tareas():
            texto = f"{t.get_codigo()} - {t.get_descripcion()}"

            if t.esta_completada():
                texto += " [Hecho]"

            self.lista.insert(tk.END, texto)