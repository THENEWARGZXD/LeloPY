from servicio.estudiante_servicio import EstudianteServicio

from servicio.estudiante_servicio import EstudianteServicio

#metodo:ligado a una clase y sus objetos
#funcion:Independiente, no pertenece a ninguna clase u objeto
#Crear Leer Actualizar Eliminar (CRUD)
#Una clase en Python es una plantilla o plano para crear objetos

class EstudianteControlador:
    @staticmethod
    def listar():
        return EstudianteServicio.listar()
    #le pide a servicio que devuelva un estudiante

    @staticmethod
    def crear(nombre, apellido, fecha_de_nacimiento, dni):
        return EstudianteServicio.crear(nombre, apellido, fecha_de_nacimiento, dni)
    #le pide a servicio que cree un estudiante

    @staticmethod
    def eliminar(id_estudiante):
        return EstudianteServicio.eliminar(id_estudiante)
    #le pide a servicio que elimine un estudiante

    @staticmethod
    def actualizar(id_estudiante, nombre=None, apellido=None, fecha_de_nacimiento=None, dni=None):
        return EstudianteServicio.actualizar(id_estudiante, nombre, apellido, fecha_de_nacimiento, dni)
    #le pide a servicio que sobrescriba un estudiante