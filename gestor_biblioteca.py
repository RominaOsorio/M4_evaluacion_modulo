# https://github.com/RominaOsorio/M4_evaluacion_modulo

import os
import json


class Libro:
    def __init__(self, titulo, autor, anio, estado="Disponible"):
        self.titulo = titulo
        self.autor = autor
        self.anio = anio
        self.estado = estado

    def to_dict(self):
        return {
            "tipo": "Fisico",
            "titulo": self.titulo,
            "autor": self.autor,
            "anio": self.anio,
            "estado": self.estado,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(data["titulo"], data["autor"], data["anio"], data["estado"])

    def __str__(self):
        return f"Título: {self.titulo}, Autor: {self.autor}, Año: {self.anio}, Estado: {self.estado}"


class LibroDigital(Libro):
    FORMATOS_VALIDOS = ["pdf", "epub"]

    def __init__(self, titulo, autor, anio, formato, estado="Disponible"):
        formato = formato.lower()
        if formato not in self.FORMATOS_VALIDOS:
            raise ValueError(
                f"Formato inválido. Solo se permite: {', '.join(self.FORMATOS_VALIDOS)}"
            )
        super().__init__(titulo, autor, anio, estado)
        self.formato = formato.upper()  # guardamos en mayúsculas por consistencia

    def to_dict(self):
        data = super().to_dict()
        data["tipo"] = "Digital"
        data["formato"] = self.formato
        return data

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["titulo"],
            data["autor"],
            data["anio"],
            data.get("formato", "PDF"),
            data["estado"],
        )

    def __str__(self):
        return f"{super().__str__()}, Formato: {self.formato}"


class Biblioteca:
    def __init__(self, archivo="biblioteca.txt"):
        self.libros = []
        self.archivo = archivo
        self.cargar_desde_archivo()

    def agregar_libro(self, libro):
        self.libros.append(libro)
        print(f"\nLibro '{libro.titulo}' agregado correctamente.")

    def eliminar_libro(self, titulo):
        if not self.libros:
            print("\nNo hay libros en la biblioteca para eliminar.")
            return

        for libro in self.libros:
            if libro.titulo.lower() == titulo.lower():
                self.libros.remove(libro)
                print(f"Libro '{titulo}' eliminado correctamente.")
                return
        print(f"No se encontró el libro '{titulo}'.")

    def listar_libros(self):
        if not self.libros:
            print("\nNo hay libros en la biblioteca.\n")
        else:
            print("\n--- Lista de libros ---")
            for libro in self.libros:
                print(libro)

    def buscar_libro(self, titulo):
        for libro in self.libros:
            if libro.titulo.lower() == titulo.lower():
                print("Libro encontrado:")
                print(libro)
                return libro
        print(f"\nNo se encontró el libro '{titulo}'.")
        return None

    def marcar_prestado(self, titulo):
        libro = self.buscar_libro(titulo)
        if libro:
            if libro.estado == "Prestado":
                print(f"El libro '{titulo}' ya está prestado.")
            else:
                libro.estado = "Prestado"
                print(f"\nLibro '{titulo}' marcado como prestado.")

    def devolver_libro(self, titulo):
        libro = self.buscar_libro(titulo)
        if libro:
            if libro.estado == "Disponible":
                print(f"El libro '{titulo}' ya está disponible.")
            else:
                libro.estado = "Disponible"
                print(f"\nLibro '{titulo}' devuelto correctamente.")

    def guardar_en_archivo(self):
        with open(self.archivo, "w", encoding="utf-8") as f:
            json.dump(
                [libro.to_dict() for libro in self.libros],
                f,
                indent=4,
                ensure_ascii=False,
            )

    def cargar_desde_archivo(self):
        if not os.path.exists(self.archivo):
            return
        with open(self.archivo, "r", encoding="utf-8") as f:
            try:
                data = json.load(f)
                for item in data:
                    if item["tipo"] == "Digital":
                        libro = LibroDigital.from_dict(item)
                    else:
                        libro = Libro.from_dict(item)
                    self.libros.append(libro)
            except json.JSONDecodeError:
                pass


def menu():
    biblioteca = Biblioteca()
    while True:
        print("\n--- Gestor de Biblioteca ---")
        print("1. Agregar libro")
        print("2. Eliminar libro")
        print("3. Ver todos los libros")
        print("4. Buscar libro")
        print("5. Marcar libro como prestado")
        print("6. Devolver libro")
        print("7. Salir")
        opcion = input("Elige una opción: ")

        if opcion == "1":
            while True:
                tipo = input(
                    "\n¿Es un libro digital o físico? (digital/fisico): "
                ).lower()
                if tipo in ["digital", "fisico"]:
                    break
                print("\nOpción no válida.")

            titulo = input("Título: ")
            autor = input("Autor: ")

            while True:
                anio = input("Año de publicación: ")
                if anio.isdigit():
                    break
                print("Por favor, ingresa un año válido (solo números).")

            if tipo == "digital":
                while True:
                    formato = input("Formato (PDF/ePub): ").strip()
                    try:
                        libro = LibroDigital(titulo, autor, anio, formato)
                        break
                    except ValueError as e:
                        print(e)
                        continue
            else:
                libro = Libro(titulo, autor, anio)

            biblioteca.agregar_libro(libro)

        elif opcion == "2":
            titulo = input("Título del libro a eliminar: ")
            biblioteca.eliminar_libro(titulo)

        elif opcion == "3":
            biblioteca.listar_libros()

        elif opcion == "4":
            titulo = input("Título del libro a buscar: ")
            biblioteca.buscar_libro(titulo)

        elif opcion == "5":
            titulo = input("Título del libro a marcar como prestado: ")
            biblioteca.marcar_prestado(titulo)

        elif opcion == "6":
            titulo = input("Título del libro a devolver: ")
            biblioteca.devolver_libro(titulo)

        elif opcion == "7":
            biblioteca.guardar_en_archivo()
            print("\n Libros guardados en 'biblioteca.txt'")
            print("¡Hasta luego!\n")
            break

        else:
            print("\n Opción inválida. Intenta nuevamente.\n")


if __name__ == "__main__":
    menu()
