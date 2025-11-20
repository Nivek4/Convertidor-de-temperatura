class Calculadora:
    """
    Clase que realiza las funciones básicas de una calculadora.
    
    Permite realizar operaciones matemáticas simples como suma, resta, 
    multiplicación y división. Además, almacena en un historial cada 
    una de las operaciones realizadas.
    """

    def __init__(self):
        """
        Crea una lista vacía que funciona como historial de operaciones.
        """
        self.historial = []

    def suma(self, a, b):
        """
        Retorna la suma de dos números.

        Args:
            a (float): Primer número.
            b (float): Segundo número.
        
        Returns:
            float: Resultado de la suma.
        """
        resultado = a + b
        self.historial.append(f"{a} + {b} = {resultado}")
        return resultado

    def resta(self, a, b):
        """
        Retorna la resta de dos números.

        Args:
            a (float): Primer número.
            b (float): Segundo número.

        Returns:
            float: Resultado de la resta.
        """
        resultado = a - b
        self.historial.append(f"{a} - {b} = {resultado}")
        return resultado

    def multiplicacion(self, a, b):
        """
        Retorna la multiplicación de dos números.

        Args:
            a (float): Primer número.
            b (float): Segundo número.

        Returns:
            float: Resultado de la multiplicación.
        """
        resultado = a * b
        self.historial.append(f"{a} * {b} = {resultado}")
        return resultado

    def division(self, a, b):
        """
        Retorna la división de dos números.

        Args:
            a (float): Primer número.
            b (float): Segundo número.

        Returns:
            float | str: Resultado de la división o mensaje de error.
        """
        if b == 0:
            self.historial.append(f"{a} / {b} = Error (división por cero)")
            return "ERROR: División por cero"
        resultado = a / b
        self.historial.append(f"{a} / {b} = {resultado}")
        return resultado

    def mostrar_historial(self):
        """
        Muestra el historial de operaciones realizadas.

        Si no hay operaciones registradas se le indica al usuario.
        """
        print("Historial de operaciones:")
        if not self.historial:
            print("No hay operaciones registradas")
        else:
            for resultado in self.historial:
                print(resultado)

    def ejecutar(self):
        """
        Inicia la interfaz interactiva de la calculadora en consola.

        Permite seleccionar operaciones, ingresar números y visualizar
        los resultados o el historial de operaciones.
        """
        while True:
            print("CALCULADORA")
            print("1. SUMAR")
            print("2. RESTAR")
            print("3. MULTIPLICAR")
            print("4. DIVIDIR")
            print("5. VER HISTORIAL")
            print("6. SALIR")

            try:
                opcion = int(input("Seleccione una opción del (1-6): "))
            except ValueError:
                print("Debes ingresar un número del 1 al 6.")
                continue

            if opcion == 6:
                print("Hasta luego")
                break

            elif opcion == 5:
                self.mostrar_historial()

            elif opcion in [1, 2, 3, 4]:
                try:
                    a = float(input("Ingrese el primer número: "))
                    b = float(input("Ingrese el segundo número: "))

                    if opcion == 1:
                        print("Resultado:", self.suma(a, b))
                    elif opcion == 2:
                        print("Resultado:", self.resta(a, b))
                    elif opcion == 3:
                        print("Resultado:", self.multiplicacion(a, b))
                    elif opcion == 4:
                        print("Resultado:", self.division(a, b))

                except ValueError:
                    print("Error: Debes ingresar números válidos.")

            else:
                print("Opción no válida. Intenta otra vez.")

if __name__ == "__main__":
    calculadora = Calculadora()
    calculadora.ejecutar()