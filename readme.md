## Gestor de Biblioteca en Python

Este proyecto corresponde a un sistema de gestión de biblioteca desarrollado en Python.
Permite administrar libros físicos y digitales, controlar su estado (disponible o prestado) y almacenar la información en un archivo local para su persistencia.

---

### Funcionalidades

- Agregar libros físicos o digitales
- Validación de formatos digitales (PDF y ePub)
- Eliminar libros por título
- Listar todos los libros registrados
- Buscar un libro específico
- Marcar libros como prestados o devueltos
- Guardar y cargar información automáticamente desde `biblioteca.txt`

---

### Ejemplo de Uso

Al ejecutar el programa, se despliega un menú interactivo:

--- Gestor de Biblioteca ---
1. Agregar libro
2. Eliminar libro
3. Ver todos los libros
4. Buscar libro
5. Marcar libro como prestado
6. Devolver libro
7. Salir

### Requisitos

- Python 3.8 o superior
- No requiere librerías externas (solo módulos estándar: `os`, `json`).

---

### Ejecución

Desde la terminal:

```bash
python gestor_biblioteca.py