class SuscripcionExpiradaError(Exception):
    """Se lanza cuando se intenta usar una función Pro sin suscripción activa."""


class PuntosInsuficientesError(Exception):
    """Se lanza cuando no hay gemas suficientes para completar una operación."""


def _validar_entero(cantidad, nombre, minimo):
    if not isinstance(cantidad, int) or isinstance(cantidad, bool):
        raise TypeError(f"{nombre} debe ser un número entero.")
    if cantidad < minimo:
        raise ValueError(f"{nombre} debe ser mayor o igual que {minimo}.")


class PerfilMovil:
    def __init__(
        self,
        username: str,
        gemas: int = 50,
        racha_dias: int = 1,
        notificaciones_activas: bool = True,
    ):
        _validar_entero(gemas, "Las gemas", 0)

        self.username = username
        self.gemas = gemas
        self.racha_dias = racha_dias
        self.notificaciones_activas = notificaciones_activas

    def ganar_gemas(self, cantidad: int) -> int:
        _validar_entero(cantidad, "La cantidad de gemas", 1)

        self.gemas += cantidad
        return self.gemas

    def gastar_gemas(self, cantidad: int) -> int:
        _validar_entero(cantidad, "La cantidad de gemas", 1)
        if cantidad > self.gemas:
            raise PuntosInsuficientesError("No tienes gemas suficientes.")

        self.gemas -= cantidad
        return self.gemas


class PerfilPro(PerfilMovil):
    def __init__(
        self,
        username: str,
        meses_suscripcion: int,
        gemas: int = 50,
        racha_dias: int = 1,
        notificaciones_activas: bool = True,
    ):
        super().__init__(
            username=username,
            gemas=gemas,
            racha_dias=racha_dias,
            notificaciones_activas=notificaciones_activas,
        )

        _validar_entero(meses_suscripcion, "Los meses de suscripción", 1)

        self.meses_suscripcion = meses_suscripcion
        self.es_pro = True

    def descargar_contenido_offline(self) -> str:
        if self.meses_suscripcion <= 0:
            self.es_pro = False
            raise SuscripcionExpiradaError("La suscripción Pro ha expirado.")

        return "Descarga de contenido offline realizada correctamente."
