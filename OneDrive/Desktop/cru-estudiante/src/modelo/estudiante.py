from peewee import *
from basedato.conexion import db

class Estudiante(Model):
    nombre = CharField()
    apellido = CharField()
    fecha_de_nacimiento = CharField()
    dni = IntegerField()

    class Meta:
        database = db
        table_name = "estudiantes"