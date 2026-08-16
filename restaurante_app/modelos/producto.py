CATEGORIAS_VALIDAS: tuple[str, ...] = (
    "entrada",
    "plato_fuerte",
    "postre",
    "bebida",
    "acompañamiento",
)

PRECIO_MAXIMO: float = 60.0


class Producto:
    def __init__(
        self,
        codigo: str,
        nombre: str,
        categoria: str,
        precio: float,
    ) -> None:
        self.codigo: str = Producto.normalizar_codigo(codigo)
        self.nombre: str = nombre.strip()
        self.categoria: str = Producto.validar_categoria(categoria)
        self.precio: float = Producto.validar_precio(precio)

    @staticmethod
    def normalizar_codigo(codigo: str) -> str:
        valor = codigo.strip().upper()
        if len(valor) < 2:
            raise ValueError("El código debe tener al menos 2 caracteres.")
        return valor

    @staticmethod
    def validar_categoria(categoria: str) -> str:
        valor = categoria.strip().lower()
        if valor not in CATEGORIAS_VALIDAS:
            raise ValueError(
                f"Categoría '{categoria}' no reconocida. "
                f"Opciones: {', '.join(CATEGORIAS_VALIDAS)}."
            )
        return valor

    @staticmethod
    def validar_precio(precio: float) -> float:
        if precio <= 0:
            raise ValueError("El precio debe ser mayor a cero.")
        if precio > PRECIO_MAXIMO:
            raise ValueError(f"El precio no puede superar ${PRECIO_MAXIMO:.2f}.")
        return round(precio, 2)

    def mostrar_informacion(self) -> str:
        return (
            f"Código: {self.codigo} | {self.nombre} "
            f"[{self.categoria}] — ${self.precio:.2f}"
        )
