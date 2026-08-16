# restaurante_app · Semana 9

> **Estudiante:** Joselyn Yomaira Fuentes Rosero  
> **Materia:** Programación Orientada a Objetos — UEA  
> **Entrega:** Semana 9 — Estructuras de datos en Python

---

## ¿Qué hace este sistema?

`restaurante_app` administra los productos y usuarios de un restaurante. En esta versión se incorporaron las cuatro estructuras de datos fundamentales de Python — `list`, `tuple`, `dict` y `set` — cada una asignada a una responsabilidad concreta dentro del programa. El sistema corre completamente desde la consola y no requiere ninguna dependencia externa.

---

## Organización del código

```
restaurante_app/
├── modelos/
│   ├── __init__.py
│   ├── producto.py      # Clase Producto con validadores estáticos
│   └── usuario.py       # Clase Usuario con validadores estáticos
├── servicios/
│   ├── __init__.py
│   └── restaurante.py   # Clase Restaurante — administra colecciones y operaciones
└── main.py              # Menú interactivo y punto de entrada
README.md
```

Cada capa tiene una sola responsabilidad: `modelos/` define entidades, `servicios/` gestiona colecciones y reglas de negocio, y `main.py` coordina la interacción con el usuario sin tocar directamente ninguna colección interna.

---

## Uso de estructuras de datos

### `list` — colecciones dinámicas
Las listas `_productos` y `_usuarios` dentro de `Restaurante` almacenan los objetos registrados durante la sesión. Se utilizan para todas las operaciones de registro, búsqueda, actualización, eliminación y listado, porque el tamaño de la colección varía en tiempo de ejecución.

### `tuple` — información fija
`DATOS_RESTAURANTE` almacena el nombre, dirección y horario del local. `OPCIONES_MENU` contiene los textos del menú. Ambas son tuplas porque esos datos no deben modificarse durante la ejecución.

### `dict` — relación clave → valor
`_precios_registrados` asocia cada código de producto con su último precio conocido, permitiendo consulta directa sin recorrer la lista. En `main.py`, el diccionario `acciones` vincula cada número de opción con la función correspondiente.

### `set` — valores únicos
`_alergenos_reportados` acumula los alérgenos informados por los clientes sin duplicados. `obtener_categorias_unicas()` devuelve un conjunto construido por comprensión sobre la lista de productos.

---

## Cómo ejecutar

```bash
# Requiere Python 3.10 o superior
git clone <url-del-repositorio>
cd restaurante_app
python main.py
```

---

## Reflexión

Elegir la estructura correcta es parte del diseño. Una lista permite modificar la colección con facilidad; una tupla protege datos que no deben cambiar; un diccionario hace explícita una relación clave–valor y evita búsquedas lineales; un conjunto garantiza unicidad sin esfuerzo adicional. Usar la estructura equivocada produce código que funciona pero que es más difícil de leer, mantener y extender.
