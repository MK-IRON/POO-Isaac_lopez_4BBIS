from productos import Producto, ProductoNoEncontrado


class Inventario:
    def __init__(self):
        self.productos = {
            "sarten": Producto("sarten", 5),
            "salchichas": Producto("salchichas", 10),
            "pan": Producto("pan", 30),
        }

    def retirar_producto(self, codigo, cantidad):
        producto = self.productos.get(codigo)
        if producto is None:
            raise ProductoNoEncontrado(
                f"El producto con código '{codigo}' no se encuentra en el inventario."
            )
        producto.retirar(cantidad)
