DOMINIOS_VALIDOS: tuple[str, ...] = (
    "gmail.com",
    "hotmail.com",
    "outlook.com",
    "uea.edu.ec",
    "yahoo.es",
)


class Usuario:
    def __init__(
        self,
        identificacion: str,
        nombre: str,
        correo: str,
    ) -> None:
        self.identificacion: str = Usuario.validar_identificacion(identificacion)
        self.nombre: str = Usuario.validar_nombre(nombre)
        self.correo: str = Usuario.normalizar_correo(correo)

    @staticmethod
    def validar_identificacion(identificacion: str) -> str:
        valor = identificacion.strip()
        if not valor.isdigit():
            raise ValueError("La identificación debe contener únicamente dígitos.")
        if len(valor) < 6:
            raise ValueError("La identificación debe tener al menos 6 dígitos.")
        return valor

    @staticmethod
    def validar_nombre(nombre: str) -> str:
        partes = nombre.strip().split()
        if len(partes) < 2:
            raise ValueError("Ingrese nombre y apellido completos.")
        return " ".join(partes)

    @staticmethod
    def normalizar_correo(correo: str) -> str:
        valor = correo.strip().lower()
        if "@" not in valor:
            raise ValueError("El correo debe contener '@'.")
        dominio = valor.split("@")[-1]
        if dominio not in DOMINIOS_VALIDOS:
            raise ValueError(
                f"Dominio '{dominio}' no permitido. "
                f"Válidos: {', '.join(DOMINIOS_VALIDOS)}."
            )
        return valor

    def mostrar_informacion(self) -> str:
        return (
            f"ID: {self.identificacion} | {self.nombre} "
            f"<{self.correo}>"
        )
