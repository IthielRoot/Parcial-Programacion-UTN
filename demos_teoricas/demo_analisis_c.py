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
    
    from PARCIAL_PROGRAMACION.validaciones import es_numero_flotante, es_numero_entero
    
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