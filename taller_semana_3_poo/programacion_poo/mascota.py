"""
Módulo que define la clase Mascota bajo el paradigma de Programación Orientada a Objetos.
"""


class Mascota:
    """Representa una mascota con sus datos básicos y comportamientos."""

    def __init__(self, nombre: str, especie: str, edad: int):
        # Atributos de instancia
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self) -> None:
        """Muestra en consola los datos de la mascota."""
        print(f"Nombre : {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad   : {self.edad} años")

    def hacer_sonido(self) -> None:
        """Simula el sonido característico según la especie de la mascota."""
        especie_limpia = self.especie.strip().lower()

        if especie_limpia in ("perro", "canino"):
            sonido = "¡Guau, guau!"
        elif especie_limpia in ("gato", "felino"):
            sonido = "¡Miau!"
        elif especie_limpia in ("ave", "pájaro", "loro"):
            sonido = "¡Pío, pío!"
        else:
            sonido = "¡Sonido de mascota!"

        print(f"{self.nombre} ({self.especie}) dice: {sonido}")
