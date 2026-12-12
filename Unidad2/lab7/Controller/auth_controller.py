import mysql.connector


class AuthController:
    def __init__(self, modelo, vista):
        self.modelo = modelo
        self.vista = vista
        self.vista.btn_ingresar.config(command=self.iniciar_sesion)

    def iniciar_sesion(self):
        username, password = self.vista.obtener_datos()
        if not username or not password:
            self.vista.mostrar_mensaje(
                "Campos vacíos",
                "Por favor ingresa usuario y contraseña.",
                "warning",
            )
            return

        try:
            usuario = self.modelo.autenticar(username, password)
        except mysql.connector.Error:
            self.vista.mostrar_mensaje(
                "Error de conexión",
                "No fue posible consultar MySQL. Verifica XAMPP y la configuración.",
                "error",
            )
            return

        if usuario is None:
            self.vista.mostrar_mensaje(
                "Error de acceso", "Usuario o contraseña incorrectos.", "error"
            )
            return

        nombre = usuario.get("nombre", "Usuario")
        self.vista.mostrar_mensaje(
            "Bienvenido", f"¡Hola {nombre}! Acceso concedido."
        )
        self.vista.abrir_dashboard(nombre)
