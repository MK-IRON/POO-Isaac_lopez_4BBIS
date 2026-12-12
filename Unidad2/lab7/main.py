import tkinter as tk
from Views.login_view import LoginVentana
from Models.login_model import UserModel
from Controller.auth_controller import AuthController

if __name__ == "__main__":
    root = tk.Tk()
    vista = LoginVentana(root)
    modelo = UserModel()
    AuthController(modelo, vista)
    root.mainloop()
