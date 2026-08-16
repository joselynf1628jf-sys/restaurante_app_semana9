from modelos.producto import Producto
from modelos.usuario import Usuario

# Tupla con datos fijos del establecimiento (no cambian en ejecución)
DATOS_RESTAURANTE: tuple[str, str, str] = (
    "Restaurante Sabor Amazónico",
    "Av. Principal s/n, Puyo",
    "Lunes a domingo: 08:00 – 22:00",
)


class Restaurante:
    def __init__(self) -> None:
        # Lista dinámica de objetos Producto
        self._productos: list[Producto] = []
        # Lista dinámica de objetos Usuario
        self._usuarios: list[Usuario] = []
        # Diccionario: código → último precio registrado para consulta rápida
        self._precios_registrados: dict[str, float] = {}
        # Conjunto: alérgenos únicos reportados por los clientes
        self._alergenos_reportados: set[str] = set()

    @staticmethod
    def obtener_datos_restaurante() -> tuple[str, str, str]:
        return DATOS_RESTAURANTE

    # ── Productos ─────────────────────────────────────────────────────────────

    def registrar_producto(self, producto: Producto) -> None:
        if self._codigo_existe(producto.codigo):
            raise ValueError(
                f"El código '{producto.codigo}' ya está en uso."
            )
        self._productos.append(producto)
        self._precios_registrados[producto.codigo] = producto.precio

    def buscar_producto(self, codigo: str) -> Producto | None:
        codigo_norm = codigo.strip().upper()
        for p in self._productos:
            if p.codigo == codigo_norm:
                return p
        return None

    def actualizar_producto(
        self,
        codigo: str,
        nuevo_nombre: str | None = None,
        nueva_categoria: str | None = None,
        nuevo_precio: float | None = None,
    ) -> bool:
        producto = self.buscar_producto(codigo)
        if producto is None:
            return False
        if nuevo_nombre is not None:
            producto.nombre = nuevo_nombre.strip()
        if nueva_categoria is not None:
            producto.categoria = Producto.validar_categoria(nueva_categoria)
        if nuevo_precio is not None:
            producto.precio = Producto.validar_precio(nuevo_precio)
            self._precios_registrados[producto.codigo] = producto.precio
        return True

    def eliminar_producto(self, codigo: str) -> bool:
        codigo_norm = codigo.strip().upper()
        for i, p in enumerate(self._productos):
            if p.codigo == codigo_norm:
                self._productos.pop(i)
                return True
        return False

    def listar_productos(self) -> list[str]:
        return [p.mostrar_informacion() for p in self._productos]

    def obtener_precio_registrado(self, codigo: str) -> float | None:
        return self._precios_registrados.get(codigo.strip().upper())

    # ── Usuarios ──────────────────────────────────────────────────────────────

    def registrar_usuario(self, usuario: Usuario) -> None:
        if self._id_existe(usuario.identificacion):
            raise ValueError(
                f"La identificación '{usuario.identificacion}' ya está registrada."
            )
        self._usuarios.append(usuario)

    def listar_usuarios(self) -> list[str]:
        return [u.mostrar_informacion() for u in self._usuarios]

    # ── Alérgenos (set) ───────────────────────────────────────────────────────

    def reportar_alergeno(self, alergeno: str) -> None:
        self._alergenos_reportados.add(alergeno.strip().lower())

    def obtener_alergenos(self) -> set[str]:
        return set(self._alergenos_reportados)

    # ── Categorías únicas (set derivado) ──────────────────────────────────────

    def obtener_categorias_unicas(self) -> set[str]:
        return {p.categoria for p in self._productos}

    # ── Auxiliares ────────────────────────────────────────────────────────────

    def _codigo_existe(self, codigo: str) -> bool:
        return any(p.codigo == codigo for p in self._productos)

    def _id_existe(self, identificacion: str) -> bool:
        return any(u.identificacion == identificacion for u in self._usuarios)
