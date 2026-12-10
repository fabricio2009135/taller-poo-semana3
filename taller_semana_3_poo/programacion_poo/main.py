"""
Archivo principal para probar la clase Mascota mediante la creación de objetos.
"""

from mascota import Mascota


def main() -> None:
    # Creación de al menos dos objetos de la clase Mascota
    mascota_1 = Mascota("Toby", "Perro", 3)
    mascota_2 = Mascota("Michi", "Gato", 2)

    print("=== Mascota 1 ===")
    mascota_1.mostrar_informacion()
    mascota_1.hacer_sonido()

    print("\n=== Mascota 2 ===")
    mascota_2.mostrar_informacion()
    mascota_2.hacer_sonido()


if __name__ == "__main__":
    main()
