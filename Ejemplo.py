# CONSTANTE
LIMITE_TABLA=10

# FUNCIONES

def generar_tabla(numero):
    """
    Genera la tabla de multiplicar de un número.
    Recibe: numero (int): número base de la tabla.
    Devuelve: Nada, imprime la tabla.
    """

    # Calcula el resultado del numero dado por la base del 1 al limite de la tabla (por defecto 10)
    for i in range(1, LIMITE_TABLA + 1):
        resultado = numero * i  # resultado de la multiplicación
        print(f"{numero} x {i} = {resultado}")  # muestra numero por base igual a resultado, en consola

def resolver_ecuacion_cuadratica(a, b, c):
    """
    Resuelve una ecuación cuadrática de la forma: ax² + bx + c = 0
    Recibe: a (float), b (float), c (float)
    Devuelve: tuple: soluciones de la ecuación
    """

    try:
        # Validación: 'a' no puede ser 0, dado el caso fallaría en ser cuadrática
        if a == 0:
            raise ValueError("El coeficiente 'a' no puede ser 0.")

        # Cálculo del discriminante
        discriminante = (b ** 2) - (4 * a * c)  # cálculo de b^2 - 4ac

        if discriminante < 0:
            print("La ecuación no tiene soluciones reales.")  # muestra el mensaje informando que no tiene solución
            return None

        # Aplicación de fórmula general
        x1 = (-b + discriminante ** 0.5) / (2 * a)      # guarda el resultado dado el simbolo +
        x2 = (-b - discriminante ** 0.5) / (2 * a)      # guarda el resultado dado el simbolo -

        return x1, x2

    except Exception as e:
        print("Error al resolver la ecuación:", e)  # muestra mensaje de error con la excepcion devuelta

# BLOQUE MAIN

try:
    # Solicita número para tabla
    numero_usuario = int(input("Ingrese un número para su tabla: "))  # número ingresado
    generar_tabla(numero_usuario)

    print("\nResolución de ecuación cuadrática")

    # Solicita coeficientes
    a = float(input("Ingrese valor de a: "))
    b = float(input("Ingrese valor de b: "))
    c = float(input("Ingrese valor de c: "))

    soluciones = resolver_ecuacion_cuadratica(a, b, c)  # guarda el/los resultado(s) de la ecuación

    if soluciones:
        print("Soluciones:", soluciones)  # muestra soluciones

except ValueError:
    print("Entrada inválida. Debe ingresar valores numéricos.") # muestra un mensaje de error predefinido
