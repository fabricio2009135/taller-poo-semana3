# Taller Práctico - Semana 3: Programación Tradicional vs. POO en Python

**Estudiante:** Erick Fabricio Alcívar Barreiro  
**Asignatura:** Programación Orientada a Objetos  

## Descripción de los programas

Este repositorio contiene dos soluciones en Python para registrar y mostrar información básica de una mascota (**nombre**, **especie** y **edad**):

1. **Programación Tradicional (`programacion_tradicional/tradicional.py`):** Resuelve el problema mediante funciones y variables, solicitando los datos por teclado y mostrando la información de forma estructurada sin utilizar clases ni objetos.
2. **Programación Orientada a Objetos (`programacion_poo/mascota.py` y `programacion_poo/main.py`):** Modela la entidad `Mascota` con sus atributos (`nombre`, `especie`, `edad`) y sus métodos (`mostrar_informacion()` y `hacer_sonido()`), instanciando objetos desde `main.py`.

## Diferencias entre Programación Tradicional y Programación Orientada a Objetos

- **Organización del código:** En el enfoque tradicional el flujo se centra en funciones que operan sobre datos y diccionarios/variables, mientras que en la POO los datos y comportamientos asociados a una entidad se agrupan dentro de una clase (`Mascota`).
- **Reutilización y escalabilidad:** Con una clase es más directo crear múltiples instancias independientes (`mascota_1`, `mascota_2`) y ampliar comportamientos sin mezclar responsabilidades, separando la definición de la clase (`mascota.py`) de su ejecución (`main.py`).
- **Abstracción:** La POO permite representar conceptos del mundo real como objetos con estado y acciones propias, facilitando el mantenimiento conforme crece el sistema.
