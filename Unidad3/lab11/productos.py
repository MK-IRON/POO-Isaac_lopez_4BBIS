class ErrorInventario(Exception):
    pass


class CantidadInvalida(ErrorInventario):
    pass


class ProductoNoEncontrado(ErrorInventario):
    pass


class StockInsuficiente(ErrorInventario):
    pass

class Producto:
    def __init__(self, codigo, stock):
        if not isinstance(stock, int) or isinstance(stock, bool):
            raise TypeError("El stock debe ser un número entero.")
        if stock < 0:
            raise ValueError("El stock no puede ser negativo.")
        self.codigo = codigo
        self.stock = stock

    def retirar(self, cantidad):
        if not isinstance(cantidad, int) or isinstance(cantidad, bool):
            raise TypeError("La cantidad debe ser un número entero.")
        if cantidad <= 0:
            raise CantidadInvalida("La cantidad a retirar debe ser mayor que cero.")
        if cantidad > self.stock:
            raise StockInsuficiente("No hay suficiente stock para retirar la cantidad solicitada.")
        self.stock -= cantidad
