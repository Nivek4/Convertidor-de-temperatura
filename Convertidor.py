"""
Módulo para convertir temperaturas entre Celsius, Fahrenheit y Kelvin.
Cumple con las normas de estilo PEP8.
"""

KELVIN_OFFSET = 273.15


def celsius_to_fahrenheit(celsius: float) -> float:
    """Convierte grados Celsius a Fahrenheit."""
    return (celsius * 9 / 5) + 32


def celsius_to_kelvin(celsius: float) -> float:
    """Convierte grados Celsius a Kelvin."""
    return celsius + KELVIN_OFFSET


def kelvin_to_fahrenheit(kelvin: float) -> float:
    """Convierte Kelvin a Fahrenheit."""
    celsius = kelvin - KELVIN_OFFSET
    return celsius_to_fahrenheit(celsius)


def kelvin_to_celsius(kelvin: float) -> float:
    """Convierte Kelvin a Celsius."""
    return kelvin - KELVIN_OFFSET


def fahrenheit_to_kelvin(fahrenheit: float) -> float:
    """Convierte Fahrenheit a Kelvin."""
    celsius = fahrenheit_to_celsius(fahrenheit)
    return celsius_to_kelvin(celsius)


def fahrenheit_to_celsius(fahrenheit: float) -> float:
    """Convierte Fahrenheit a Celsius."""
    return (fahrenheit - 32) * 5 / 9


def mostrar_menu() -> None:
    """Muestra el menú de conversiones disponible."""
    print("\n=== CONVERTIDOR DE TEMPERATURAS ===")
    print("1. Celsius → Fahrenheit")
    print("2. Celsius → Kelvin")
    print("3. Kelvin → Fahrenheit")
    print("4. Kelvin → Celsius")
    print("5. Fahrenheit → Kelvin")
    print("6. Fahrenheit → Celsius")
    print("0. Salir")


def main() -> None:
    """Función principal del programa."""
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "0":
            print("Saliendo del programa...")
            break

        valor = float(input("Ingrese el valor de temperatura a convertir: "))

        if opcion == "1":
            print("Resultado:", celsius_to_fahrenheit(valor))
        elif opcion == "2":
            print("Resultado:", celsius_to_kelvin(valor))
        elif opcion == "3":
            print("Resultado:", kelvin_to_fahrenheit(valor))
        elif opcion == "4":
            print("Resultado:", kelvin_to_celsius(valor))
        elif opcion == "5":
            print("Resultado:", fahrenheit_to_kelvin(valor))
        elif opcion == "6":
            print("Resultado:", fahrenheit_to_celsius(valor))
        else:
            print("Opción inválida, intente de nuevo.")


if __name__ == "__main__":
    main()