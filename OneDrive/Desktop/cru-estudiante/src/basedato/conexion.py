from peewee import MySQLDatabase
#local
db = MySQLDatabase(
    "estudiante-db",
    user="root",
    password="",
    host="localhost",
    port=3306
)
#peewee lo que hace es algo similar a traducir lo recibido a las equivalencias
#por ej codigo de python traduce lo recibido y busca equivalencias lo mas similares para SQL

#MySQLDatabase se encarga de importar codigo de base de datos de SQL