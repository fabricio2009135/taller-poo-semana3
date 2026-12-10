"""
Programa 1: Gestión básica de mascotas utilizando Programación Tradicional.
No utiliza clases ni objetos; se apoya en funciones, variables y entrada por teclado.
"""


def registrar_mascota() -> dict:
    """Solicita los datos básicos de una mascota por teclado y los retorna."""
    print("\n--- Registro de Mascota ---")
    nombre = input("Ingrese el nombre de la mascota: ").strip()
    especie = input("Ingrese la especie (perro, gato, ave, etc.): ").strip()

    # Validación sencilla para asegurar que la edad sea un número entero positivo
    while True:
        edad_texto = input("Ingrese la edad en años: ").strip()
        if edad_texto.isdigit() and int(edad_texto) >= 0:
            edad = int(edad_texto)
            break
        print("Por favor, ingrese una edad válida (número entero mayor o igual a 0).")

    return {
        "nombre": nombre,
        "especie": especie,
        "edad": edad,
    }


def mostrar_mascota(mascota: dict) -> None:
    """Muestra la información registrada de la mascota de forma organizada."""
    print("\n=== Información de la Mascota ===")
    print(f"Nombre : {mascota['nombre']}")
    print(f"Especie: {mascota['especie']}")
    print(f"Edad   : {mascota['edad']} años")
    print("=================================")


def main() -> None:
    """Función principal que coordina el registro y visualización."""
    mascota_registrada = registrar_mascota()
    mostrar_mascota(mascota_registrada)


if __name__ == "__main__":
    main()
