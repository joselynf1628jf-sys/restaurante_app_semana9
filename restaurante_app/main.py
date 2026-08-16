import sys
from modelos.producto import Producto, CATEGORIAS_VALIDAS
from modelos.usuario import Usuario, DOMINIOS_VALIDOS
from servicios.restaurante import Restaurante

# Tupla con las opciones fijas del menú principal
OPCIONES_MENU: tuple[str, ...] = (
    "Registrar producto",
    "Buscar producto",
    "Actualizar producto",
    "Eliminar producto",
    "Listar productos",
    "Registrar usuario",
    "Listar usuarios",
    "Mostrar categorías",
    "Reportar alérgeno",
    "Salir",
)


def leer_float(mensaje: str) -> float:
    while True:
        try:
            return float(input(mensaje).strip())
        except ValueError:
            print("  ! Ingrese un número válido.")


def mostrar_menu() -> None:
    print("\n" + "=" * 44)
    print("      SISTEMA DE RESTAURANTE")
    print("=" * 44)
    for i, opcion in enumerate(OPCIONES_MENU, start=1):
        if i in (6, 8):
            print("  " + "-" * 40)
        print(f"  {i:>2}. {opcion}")
    print("=" * 44)


def registrar_producto(restaurante: Restaurante) -> None:
    print("\n-- Registrar producto --")
    codigo = input("  Código: ")
    nombre = input("  Nombre: ")
    print(f"  Categorías: {', '.join(CATEGORIAS_VALIDAS)}")
    categoria = input("  Categoría: ")
    precio = leer_float("  Precio: ")
    try:
        p = Producto(codigo, nombre, categoria, precio)
        restaurante.registrar_producto(p)
        print(f"  ✓ {p.mostrar_informacion()}")
    except ValueError as e:
        print(f"  ✗ {e}")


def buscar_producto(restaurante: Restaurante) -> None:
    print("\n-- Buscar producto --")
    codigo = input("  Código: ")
    p = restaurante.buscar_producto(codigo)
    if p:
        precio_hist = restaurante.obtener_precio_registrado(codigo)
        print(f"  ✓ {p.mostrar_informacion()}")
        print(f"    Precio en historial: ${precio_hist:.2f}")
    else:
        print("  ✗ Producto no encontrado.")


def actualizar_producto(restaurante: Restaurante) -> None:
    print("\n-- Actualizar producto --")
    codigo = input("  Código del producto: ")
    p = restaurante.buscar_producto(codigo)
    if p is None:
        print("  ✗ Producto no encontrado.")
        return
    print(f"  Actual: {p.mostrar_informacion()}")
    print("  (Enter para conservar valor actual)")
    nuevo_nombre = input("  Nuevo nombre: ").strip() or None
    print(f"  Categorías: {', '.join(CATEGORIAS_VALIDAS)}")
    nueva_cat_raw = input("  Nueva categoría: ").strip()
    nueva_categoria = nueva_cat_raw if nueva_cat_raw else None
    precio_raw = input("  Nuevo precio: ").strip()
    nuevo_precio: float | None = None
    if precio_raw:
        try:
            nuevo_precio = float(precio_raw)
        except ValueError:
            print("  ! Precio inválido; se conserva el actual.")
    try:
        ok = restaurante.actualizar_producto(codigo, nuevo_nombre, nueva_categoria, nuevo_precio)
        if ok:
            print(f"  ✓ Actualizado: {restaurante.buscar_producto(codigo).mostrar_informacion()}")  # type: ignore[union-attr]
        else:
            print("  ✗ No se pudo actualizar.")
    except ValueError as e:
        print(f"  ✗ {e}")


def eliminar_producto(restaurante: Restaurante) -> None:
    print("\n-- Eliminar producto --")
    codigo = input("  Código: ")
    if restaurante.eliminar_producto(codigo):
        print(f"  ✓ Producto '{codigo.upper()}' eliminado.")
    else:
        print("  ✗ Producto no encontrado.")


def listar_productos(restaurante: Restaurante) -> None:
    print("\n-- Lista de productos --")
    filas = restaurante.listar_productos()
    if not filas:
        print("  Sin productos registrados.")
    else:
        for f in filas:
            print(f"  · {f}")


def registrar_usuario(restaurante: Restaurante) -> None:
    print("\n-- Registrar usuario --")
    id_ = input("  Identificación: ")
    nombre = input("  Nombre completo: ")
    print(f"  Dominios válidos: {', '.join(DOMINIOS_VALIDOS)}")
    correo = input("  Correo: ")
    try:
        u = Usuario(id_, nombre, correo)
        restaurante.registrar_usuario(u)
        print(f"  ✓ {u.mostrar_informacion()}")
    except ValueError as e:
        print(f"  ✗ {e}")


def listar_usuarios(restaurante: Restaurante) -> None:
    print("\n-- Lista de usuarios --")
    filas = restaurante.listar_usuarios()
    if not filas:
        print("  Sin usuarios registrados.")
    else:
        for f in filas:
            print(f"  · {f}")


def mostrar_categorias(restaurante: Restaurante) -> None:
    print("\n-- Categorías en uso (sin duplicados) --")
    cats: set[str] = restaurante.obtener_categorias_unicas()
    if not cats:
        print("  Sin productos registrados.")
    else:
        for c in sorted(cats):
            print(f"  · {c}")


def reportar_alergeno(restaurante: Restaurante) -> None:
    print("\n-- Reportar alérgeno --")
    alergeno = input("  Alérgeno (ej: gluten, lactosa): ").strip()
    if not alergeno:
        print("  ✗ El alérgeno no puede estar vacío.")
        return
    restaurante.reportar_alergeno(alergeno)
    todos: set[str] = restaurante.obtener_alergenos()
    print(f"  ✓ Registrado. Alérgenos reportados: {', '.join(sorted(todos))}")


def construir_acciones(restaurante: Restaurante) -> dict[str, object]:
    return {
        "1": lambda: registrar_producto(restaurante),
        "2": lambda: buscar_producto(restaurante),
        "3": lambda: actualizar_producto(restaurante),
        "4": lambda: eliminar_producto(restaurante),
        "5": lambda: listar_productos(restaurante),
        "6": lambda: registrar_usuario(restaurante),
        "7": lambda: listar_usuarios(restaurante),
        "8": lambda: mostrar_categorias(restaurante),
        "9": lambda: reportar_alergeno(restaurante),
        "10": lambda: (print("\n  Hasta luego.\n"), sys.exit(0)),
    }


def ejecutar() -> None:
    restaurante = Restaurante()
    acciones = construir_acciones(restaurante)

    nombre, direccion, horario = restaurante.obtener_datos_restaurante()
    print(f"\n  {nombre}")
    print(f"  {direccion} | {horario}\n")

    while True:
        mostrar_menu()
        opcion = input("  Opción: ").strip()
        accion = acciones.get(opcion)
        if accion:
            try:
                accion()  # type: ignore[operator]
            except Exception as e:
                print(f"  ✗ Error: {e}")
        else:
            print("  ! Opción no válida.")


if __name__ == "__main__":
    ejecutar()
