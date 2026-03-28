from modelos.tarea import Tarea

class GestorTareas:
    def __init__(self):
        self._tareas = []
        self._contador = 1

    def agregar_tarea(self, descripcion):
        tarea = Tarea(self._contador, descripcion)
        self._tareas.append(tarea)
        self._contador += 1

    def listar_tareas(self):
        return self._tareas

    def completar_tarea(self, codigo):
        for t in self._tareas:
            if t.get_codigo() == codigo:
                t.completar()

    def eliminar_tarea(self, codigo):
        self._tareas = [t for t in self._tareas if t.get_codigo() != codigo]