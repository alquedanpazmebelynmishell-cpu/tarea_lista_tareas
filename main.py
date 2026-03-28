import tkinter as tk
from servicios.tarea_servicio import GestorTareas
from ui.app_tkinter import AppTareas

if __name__ == "__main__":
    root = tk.Tk()
    gestor = GestorTareas()
    app = AppTareas(root, gestor)
    root.mainloop()