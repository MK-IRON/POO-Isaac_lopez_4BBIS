import os

import mysql.connector


class Conexion:

    def __init__(self):
        self.host = os.getenv("MYSQL_HOST", "localhost")
        self.usuario = os.getenv("MYSQL_USER", "root")
        self.password = os.getenv("MYSQL_PASSWORD", "")
        self.base_datos = os.getenv("MYSQL_DATABASE", "login_system_db")
        self.port = int(os.getenv("MYSQL_PORT", "3306"))

    def conectar(self):
        try:
            conexion = mysql.connector.connect(
                host=self.host,
                user=self.usuario,
                password=self.password,
                database=self.base_datos,
                port=self.port,
            )
            return conexion

        except mysql.connector.Error as error:
            print("Error al conectar con MySQL:", error)
            raise

