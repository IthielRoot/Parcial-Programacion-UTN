def es_numero_entero(cadena: str) -> bool:
    """
    Analiza un string caracter por caracter para verificar si representa
    un numero entero valido, evitando errores de casteo manuales.

    args:
        cadena (str): El texto ingresado por el usuario a validar.

    returns:
        bool: True si la cadena contiene solo digitos numericos, False en caso contrario.
    """
    if not cadena:
        return False
    return cadena.isdigit()


def es_numero_flotante(cadena: str) -> bool:
    """
    Valida de forma analitica si un string puede convertirse a float,
    controlando que posea solo digitos y como maximo un unico punto decimal.

    args:
        cadena (str): El texto ingresado por el usuario a validar.

    returns:
        bool: True si la cadena cumple el formato de numero real, False si es invalida.
    """
    if not cadena:
        return False
    puntos = 0
    for caracter in cadena:
        if caracter == '.':
            puntos += 1
        elif not caracter.isdigit():
            return False
    return puntos <= 1


def demostracion_parte_c_control_flujo() -> None:
    """
    Demuestra tecnicamente como el sistema analiza cadenas sin romper el programa.

    args:
        None

    returns:
        None
    """
    print("--- PARTE C: Análisis de Control de Flujo Artesanal ---")
    
    entrada_rompe_float = "150.5.2"
    entrada_con_letras = "45a0"
    
    print(f"¿Es '{entrada_rompe_float}' un flotante válido?: {es_numero_flotante(entrada_rompe_float)}")
    print(f"¿Es '{entrada_con_letras}' un entero válido?: {es_numero_entero(entrada_con_letras)}")
    print("-> Justificación: El flujo analiza carácter por carácter previniendo excepciones de casteo.")


def demostracion_parte_d_encapsulamiento(inventario: dict) -> None:
    """
    Demuestra la modularización pura y el paso de datos por referencia.

    args:
        inventario (dict): Diccionario que representa el estado del sistema.

    returns:
        None
    """
    print("\n--- PARTE D: Modularización e Integridad de Funciones ---")
    print(f"Dirección de memoria original del inventario: {id(inventario)}")
    print("-> Justificación: Las funciones reciben el diccionario por referencia en Python, ")
    print("   permitiendo modificar el inventario global sin duplicar estructuras en la memoria RAM.")


if __name__ == "__main__":
    print("=== EJECUCIÓN PARTES C Y D: ANÁLISIS Y DISEÑO DE FUNCIONES ===")
    diccionario_prueba = {}
    demostracion_parte_c_control_flujo()
    demostracion_parte_d_encapsulamiento(diccionario_prueba)