import mysql.connector
from mysql.connector import Error
from Controller.config import DB_config


class DatabaseConnection:
    def __init__(self):
        self.config = DB_config

    def obtener_conexion(self):
        try:
            return mysql.connector.connect(**self.config)
        except Error as e:
            print(f"Error al conectar con MySQL: {e}")
            raise

    def ejecutar_consulta(self, query, params=()):
        conexion = self.obtener_conexion()
        cursor = None
        try:
            cursor = conexion.cursor(dictionary=True)
            cursor.execute(query, params)
            return cursor.fetchall()
        except Error as e:
            print(f"Error en la consulta SQL: {e}")
            raise
        finally:
            if cursor is not None:
                cursor.close()
            conexion.close()
