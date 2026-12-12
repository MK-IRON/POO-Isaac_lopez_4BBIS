from Controller.database_connection import DatabaseConnection


class UserModel:
    def __init__(self, database=None):
        self.database = database or DatabaseConnection()

    def autenticar(self, username, password):
        query = """
            SELECT id_user, nombre
            FROM users
            WHERE username = %s AND passw = %s
            LIMIT 1
        """
        rows = self.database.ejecutar_consulta(query, (username, password))
        return rows[0] if rows else None

