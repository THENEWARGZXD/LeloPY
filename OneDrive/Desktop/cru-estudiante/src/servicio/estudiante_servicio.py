from modelo.estudiante import Estudiante
from basedato.conexion import db

class EstudianteServicio:
    @staticmethod
    def create_tabla():
        db.connect()
        db.create_tables([Estudiante], safe=True)
        db.close()

 #linea 6: esto define crear tabla
    #linea 7: se conecta con la base de datos
    #linea 8: crea la tabla estudiantes
    #linea 9: cierra la conexion con la base de datos 

    @staticmethod
    def crear(nombre, apellido, fecha_de_nacimiento, dni):
        estudiante = Estudiante.create(nombre=nombre, apellido=apellido, fecha_de_nacimiento=fecha_de_nacimiento, dni=dni)
        return estudiante

 #linea 19: define crear con, nombre, apellido fecha de nacimiento, y dni
    #linea 20: dentro de estudiante se guarda la funcion create que proviene de "modelo\Estudiante.py"

    @staticmethod
    def listar():
        return list(Estudiante.select())
 
 #linea 27: define listar
    #linea 28: retorna una lista de estudiantes proveniente de "modelo\Estudiante.py"
    
    @staticmethod
    def eliminar(id_estudiante):
        try:
            estudiante = Estudiante.get_by_id(id_estudiante)
            estudiante.delete_instance()
            return True
        except Estudiante.DoesNotExist:
            return False
        
 #linea 34: define eliminar segun el id de estudiante
    #linea 35: intenta
        #linea 36: dentro de "estudiante" se almacena el resultado de "get_by_id" que esta dentro de "modelo\Estudiante.py"
        #linea 37: aca lo que hace es eliminar la instancia entera del estudiante segun su id
        #linea 38: aca devuelve verdadero
    #linea 40: aca le dice que espere que estudiante no exista
         #linea 41: aca termina devolviendo falso  

    @staticmethod
    def actualizar(id_estudiante, nombre=None, apellido=None, fecha_de_nacimiento=None, dni=None):
        try:
            estudiante = Estudiante.get_by_id(id_estudiante)

            if nombre:
                estudiante.nombre = nombre
            if apellido:
                estudiante.apellido = apellido
            if fecha_de_nacimiento:
                estudiante.fecha_de_nacimiento = fecha_de_nacimiento
            if dni:
                estudiante.dni = dni

            estudiante.save()
            return True
        except Estudiante.DoesNotExist:
            return False
        
 #linea 49: define actualizar teniendo encuenta "id_estudiante, nombre, apellido, fecha_de_nacimiento, dni"
    #linea 50: aca intenta
        #linea 51: aca indica que dentro de "estudiante" se va a estar guardando "get_by_id" que esta dentro de "modelo\Estudiante.py"
        #linea 53 a 60: indica que nombre, apellido, fecha_de_nacimiento, dni son iguales a si mismos
        #linea 62: aca hace un guardado de ttodo dentro de "estudiante"
        #linea 63: retorna verdadero
    #linea 64: espera que estudiante no exista
        #linea 65: aca retorna falso

#@staticmethod<----esto define un metodo dentro de una clase
