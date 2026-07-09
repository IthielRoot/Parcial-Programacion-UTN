def demostracion_ejercicio_sets() -> None:
    """
    Desarrollo práctico para justificar técnicamente las opciones del examen sobre Conjuntos.

    args:
        None

    returns:
        None
    """
    print("=== PARTE E: DEMOSTRACIÓN PRÁCTICA (CONJUNTOS) ===")
    
    dias_atencion = set()
    dias_atencion.add("Lunes")
    dias_atencion.add("Martes")
    dias_atencion.add("Lunes")  

    print(f"1. Estructura resultante en consola: {dias_atencion}")
    print("   -> Justifica la opción correcta: 'No permiten elementos duplicados'.")

    otro_medico = {"Martes", "Jueves"}
    dias_compartidos = dias_atencion.intersection(otro_medico)
    print(f"2. Operación Intersección resultante: {dias_compartidos}")
    print("   -> Justifica la opción correcta: 'Admiten operaciones como unión e intersección'.")


if __name__ == "__main__":
    demostracion_ejercicio_sets()