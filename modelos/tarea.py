class Tarea:
    def __init__(self, codigo, descripcion):
        self._codigo = codigo
        self._descripcion = descripcion
        self._completada = False

    def get_codigo(self):
        return self._codigo

    def get_descripcion(self):
        return self._descripcion

    def esta_completada(self):
        return self._completada

    def completar(self):
        self._completada = True